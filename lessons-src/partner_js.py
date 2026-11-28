# -*- coding: utf-8 -*-
"""JS / CSS / HTML snippets for the lesson 3-4 'adventurer collects partners' theme (injected only when cfg has partners)."""

JS = r'''
  /* ---------- partners (lessons 3-4): capture / call-out ---------- */
  const PARTNERS = L.partners || [];
  const CAP_MODE = L.mode;
  const STORE = "zhuyin-adou-partners";
  const got = {};
  const prog = {};
  const called = {};
  const tapped = {};
  function pCount() { return PARTNERS.filter(function (p) { return !!got[p.key]; }).length; }
  function loadGot() {
    try {
      const o = JSON.parse(localStorage.getItem(STORE) || "{}");
      PARTNERS.forEach(function (p) { if (o && o[p.key]) got[p.key] = true; });
    } catch (e) {}
  }
  function saveGot() {
    try {
      const cur = JSON.parse(localStorage.getItem(STORE) || "{}") || {};
      PARTNERS.forEach(function (p) { if (got[p.key]) cur[p.key] = true; });
      localStorage.setItem(STORE, JSON.stringify(cur));
    } catch (e) {}
  }
  function syncCast(animate) {
    ["partnersWelcome", "partnersBreak", "partnersEnd"].forEach(function (id) {
      const root = $("#" + id);
      if (!root) return;
      $$("img[data-k]", root).forEach(function (im) {
        const done = !!got[im.getAttribute("data-k")];
        const wasSil = im.classList.contains("sil");
        const visible = !!(im.offsetParent || (im.getClientRects && im.getClientRects().length));
        if (done) {
          if (wasSil && animate && visible) {
            im.classList.remove("sil");
            im.classList.remove("reveal");
            void im.offsetWidth;
            im.classList.add("reveal");
          } else {
            im.classList.remove("sil");
            im.classList.remove("reveal");
          }
        } else {
          im.classList.add("sil");
          im.classList.remove("reveal");
        }
      });
    });
  }
  function renderBar(animate) {
    PARTNERS.forEach(function (p) {
      const slot = $("#slot-" + p.key);
      if (!slot) return;
      const done = !!got[p.key];
      slot.classList.toggle("got", done);
      slot.querySelector(".pb-name").textContent = done ? p.name : "？？？";
      const n = (CAP_MODE === "capture" && p.sym) ? (prog[p.sym] || 0) : 0;
      $$(".pb-dot", slot).forEach(function (d, i) { d.classList.toggle("on", done || i < n); });
    });
    $("#pbCount").textContent = pCount() + "／" + PARTNERS.length;
    syncCast(!!animate);
  }
  function buildBar() {
    loadGot();
    $("#pbSlots").innerHTML = PARTNERS.map(function (p) {
      let dots = "";
      if (CAP_MODE === "capture") for (let i = 0; i < L.quizPer; i++) dots += "<i class=\"pb-dot\"></i>";
      const tag = (CAP_MODE === "capture" && p.sym) ? "<b class=\"pb-sym\">" + SYMBOLS[p.sym].ch + "</b>" : "";
      return "<div class=\"pb-slot\" id=\"slot-" + p.key + "\"><img src=\"../images/" + p.img + "\" alt=\"" + p.name + "\">" +
        "<div class=\"pb-txt\"><span class=\"pb-name\">？？？</span><span class=\"pb-meta\">" + tag + dots + "</span></div></div>";
    }).join("");
    renderBar(false);
  }
  function partnerFor(sym) { return PARTNERS.filter(function (p) { return p.sym === sym; })[0]; }
  function quizAfterCorrect(q, cont) {
    if (CAP_MODE !== "capture") { cont(); return; }
    prog[q.ans] = (prog[q.ans] || 0) + 1;
    renderBar();
    const p = partnerFor(q.ans);
    if (p && !got[p.key] && prog[q.ans] >= L.quizPer) runCapture(p, "capture", cont);
    else cont();
  }
  function markTap(container, k) {
    if (CAP_MODE !== "callout" || !container || !container.id || container.id.indexOf("grp") !== 0) return;
    const gi = Number(container.id.slice(3));
    tapped[gi] = tapped[gi] || {};
    tapped[gi][k] = true;
  }
  function onGroupTap(container) {
    if (CAP_MODE !== "callout" || !container || !container.id || container.id.indexOf("grp") !== 0) return;
    const gi = Number(container.id.slice(3));
    const g = L.groups[gi];
    if (g && tapped[gi] && Object.keys(tapped[gi]).length >= g.length && !called[gi]) {
      called[gi] = true;
      const p = PARTNERS.filter(function (x) { return x.group === gi; })[0];
      if (p) setTimeout(function () { runCapture(p, "callout", function () {}); }, 350);
    }
  }
  function endPartners() {
    if (CAP_MODE === "callout") {
      PARTNERS.forEach(function (p) { got[p.key] = true; });
      saveGot();
    }
    renderBar(true);
    const ec = $("#endCount");
    if (ec) ec.textContent = CAP_MODE === "capture"
      ? "今天收服了 " + pCount() + "／" + PARTNERS.length + " 個夥伴"
      : "九個注音都複習完了，夥伴們都來了！";
  }
  let capBusy = false;
  function runCapture(p, mode, done) {
    if (capBusy) { done(); return; }
    capBusy = true;
    const ov = $("#capOverlay"), cr = $("#capCreature"), cp = $("#capCapsule"), bub = $("#capBubble"), ban = $("#capBanner");
    let finished = false;
    function fin() {
      if (finished) return;
      finished = true;
      ov.classList.add("hidden");
      got[p.key] = true;
      saveGot();
      renderBar(true);
      const slot = $("#slot-" + p.key);
      if (slot) { slot.classList.remove("pop"); void slot.offsetWidth; slot.classList.add("pop"); }
      capBusy = false;
      done();
    }
    function fly() {
      const slot = $("#slot-" + p.key).querySelector("img");
      const a = cr.getBoundingClientRect(), b = slot.getBoundingClientRect();
      const dx = (b.left + b.width / 2) - (a.left + a.width / 2), dy = (b.top + b.height / 2) - (a.top + a.height / 2);
      bub.classList.add("hidden");
      ban.classList.add("hidden");
      const sc = Math.max(0.1, b.height / a.height);
      if (cr.animate) {
        const an = cr.animate([{ transform: "translate(0,0) scale(1)", opacity: 1 },
          { transform: "translate(" + dx + "px," + dy + "px) scale(" + sc + ")", opacity: 0.9 }], { duration: 750, easing: "ease-in", fill: "forwards" });
        an.onfinish = fin;
      }
      setTimeout(fin, 1100);
    }
    function cry() {
      bub.textContent = p.cry;
      bub.classList.remove("hidden");
      speak(p.cry, { onend: function () { setTimeout(fly, 350); } });
    }
    function success() {
      cp.className = "cap-capsule open";
      ban.textContent = "收服成功！";
      ban.classList.remove("hidden");
      ding(true);
      sparkleAt(cp);
      speak("收服成功！", { onend: function () {
        cr.className = "cap-creature emerge";
        cp.classList.add("hidden");
        speak(p.joined, { onend: cry });
      } });
    }
    function wobble() {
      cp.className = "cap-capsule wobble";
      [0, 700, 1400].forEach(function (t) { setTimeout(function () { tone(330, 0.12, "square", 0.05); }, t + 250); });
      setTimeout(success, 2250);
    }
    function throwIt() {
      cr.className = "cap-creature";
      cp.className = "cap-capsule throw";
      tone(440, 0.1, "triangle", 0.08);
      setTimeout(function () { cr.className = "cap-creature absorb"; tone(660, 0.2, "sine", 0.08); }, 750);
      setTimeout(function () { cp.className = "cap-capsule land"; }, 1250);
      setTimeout(wobble, 1900);
    }
    ban.classList.add("hidden");
    bub.classList.add("hidden");
    cp.className = "cap-capsule hidden";
    cr.src = "../images/" + p.img;
    cr.alt = p.name;
    cr.className = "cap-creature appear";
    cr.getAnimations && cr.getAnimations().forEach(function (an) { an.cancel(); });
    ov.classList.remove("hidden");
    ov.setAttribute("data-mode", mode);
    if (mode === "capture") {
      speak(p.appear, { onend: function () { setTimeout(throwIt, 250); } });
    } else {
      ban.textContent = "夥伴出場！";
      ban.classList.remove("hidden");
      ding(true);
      sparkleAt(cr);
      speak(p.help, { onend: function () { setTimeout(cry, 200); } });
    }
  }
'''

CSS = r'''
/* ===== lessons 3-4: adventurer 阿豆 + partners ===== */
.adou-pic { aspect-ratio: {AW} / {AH}; }
.partner-bar { display:flex; align-items:center; justify-content:center; gap:14px; padding:6px 14px; flex-wrap:wrap;
  background:#FFF3D1; box-shadow: 0 3px 0 #F0D9A0; position:relative; z-index:2; }
.pb-title { font-weight:800; color:var(--ink); font-size:15px; white-space:nowrap; }
.pb-slots { display:flex; gap:10px; }
.pb-slot { display:flex; align-items:center; gap:8px; padding:3px 12px 3px 6px; border-radius:999px; background:#fff;
  border:2px dashed #CDBE98; min-width: 150px; }
.pb-slot img { height:40px; width:auto; filter: brightness(0) opacity(.28); transition: filter .5s ease, transform .5s ease; }
.pb-slot.got { border:2px solid #F0B429; background:#FFF8DC; }
.pb-slot.got img { filter: drop-shadow(0 2px 3px rgba(0,0,0,.2)); }
.pb-slot.pop { animation: pbpop .7s ease; }
.pb-txt { display:flex; flex-direction:column; line-height:1.15; }
.pb-name { font-weight:800; font-size:15px; color:var(--ink); }
.pb-meta { display:flex; align-items:center; gap:4px; min-height:14px; }
.pb-sym { font-size:15px; margin-right:2px; }
.pb-dot { width:11px; height:11px; border-radius:50%; background:#E6DCCE; display:inline-block; }
.pb-dot.on { background:#F0B429; box-shadow:0 0 0 2px #FFE8A3; }
.pb-count { font-weight:800; font-size:16px; background:#24343C; color:#fff; padding:4px 12px; border-radius:999px; white-space:nowrap; }
@keyframes pbpop { 0%{transform:scale(1)} 35%{transform:scale(1.25)} 100%{transform:scale(1)} }
.cap-overlay { position:fixed; inset:0; z-index:80; display:grid; place-items:center;
  background: radial-gradient(circle at 50% 42%, #FFF3C8 0%, #CFE3E0 45%, #2F4A54 100%); }
.cap-stage { position:relative; width:min(560px, 92vw); height:min(470px, 72vh); }
.cap-creature { position:absolute; left:50%; top:40%; height:min(250px, 36vh); width:auto; transform:translate(-50%,-50%);
  filter: drop-shadow(0 6px 12px rgba(0,0,0,.3)); }
.cap-creature.appear { animation: capIn .7s ease-out; }
.cap-creature.absorb { animation: capAbsorb .5s ease-in forwards; }
.cap-creature.emerge { animation: capEmerge .7s cubic-bezier(.2,1.4,.4,1); }
.cap-capsule { position:absolute; left:calc(50% - 56px); top:calc(40% - 75px); width:112px; height:auto; transform-origin:50% 100%;
  filter: drop-shadow(0 5px 6px rgba(0,0,0,.35)); }
.cap-capsule.throw { animation: capThrow .75s cubic-bezier(.3,.6,.5,1) forwards; }
.cap-capsule.land { transform: translateY(150px); animation: capLand .6s ease-in forwards; }
.cap-capsule.wobble { transform: translateY(150px); animation: capWobble .7s ease-in-out 3; }
.cap-capsule.open { transform: translateY(150px); animation: capOpen .7s ease-out forwards; }
.cap-bubble { position:absolute; left:50%; top:calc(40% - min(170px,25vh)); transform:translateX(-50%); background:#fff; color:var(--ink);
  font-weight:800; font-size:26px; padding:6px 20px; border-radius:22px; border:3px solid #F0B429; box-shadow:0 4px 0 rgba(0,0,0,.15); white-space:nowrap; }
.cap-banner { position:absolute; left:50%; bottom:6%; transform:translateX(-50%); font-size:clamp(34px,7vw,52px); font-weight:900;
  color:#fff; background:#E85D4C; padding:6px 30px; border-radius:999px; border:4px solid #fff; box-shadow:0 6px 0 rgba(0,0,0,.2);
  white-space:nowrap; animation: capBanner .6s cubic-bezier(.2,1.4,.4,1); }
@keyframes capIn { 0%{transform:translate(-50%,-30%) scale(.2); opacity:0} 100%{transform:translate(-50%,-50%) scale(1); opacity:1} }
@keyframes capAbsorb { 0%{transform:translate(-50%,-50%) scale(1); opacity:1; filter:brightness(1)} 60%{filter:brightness(3)} 100%{transform:translate(-50%,-50%) scale(.05); opacity:0} }
@keyframes capEmerge { 0%{transform:translate(-50%,-10%) scale(.1); opacity:0} 100%{transform:translate(-50%,-50%) scale(1); opacity:1} }
@keyframes capThrow { 0%{transform:translate(-300px,230px) rotate(-420deg) scale(.7)} 55%{transform:translate(-120px,-80px) rotate(-200deg) scale(1)} 100%{transform:translate(0,0) rotate(0) scale(1)} }
@keyframes capLand { 0%{transform:translateY(0)} 60%{transform:translateY(150px)} 78%{transform:translateY(118px)} 100%{transform:translateY(150px)} }
@keyframes capWobble { 0%,100%{transform:translateY(150px) rotate(0)} 20%{transform:translateY(150px) rotate(-24deg)} 50%{transform:translateY(150px) rotate(0)} 70%{transform:translateY(150px) rotate(24deg)} }
@keyframes capOpen { 0%{transform:translateY(150px) scale(1); filter:brightness(1)} 40%{transform:translateY(150px) scale(1.35); filter:brightness(2.4)} 100%{transform:translateY(150px) scale(0); opacity:0} }
@keyframes capBanner { 0%{transform:translateX(-50%) scale(.3); opacity:0} 100%{transform:translateX(-50%) scale(1); opacity:1} }
.bobbing { animation: bob 2.2s ease-in-out infinite; }
.cre-row { display:flex; align-items:flex-end; justify-content:center; gap:6px; }
.cre-row img { height:100%; width:auto; display:block; filter: drop-shadow(0 4px 8px rgba(36,52,60,.22)); }
.cre-row img.sil { filter: brightness(0) opacity(.3); }
.cre-row img.reveal { animation: creReveal .7s ease forwards; }
@keyframes creReveal {
  0% { filter: brightness(0) opacity(.3); transform: scale(.86); }
  55% { filter: brightness(1.15) opacity(1); transform: scale(1.08); }
  100% { filter: drop-shadow(0 4px 8px rgba(36,52,60,.22)); transform: scale(1); }
}
.welcome-cast .cre-row, .cast-break .cre-row, .cast-end .cre-row { height: 150px; }
.cast-break .capsule-pic { height: 130px; width:auto; }
.cast-break .adou-pic, .cast-end .adou-pic { height: 200px; }
.mascot-pic.cre-row { aspect-ratio: auto; }
@media (max-width: 700px) { .pb-slot { min-width: 0; padding-right:8px; } .pb-title { display:none; } .welcome-cast .cre-row, .cast-break .cre-row, .cast-end .cre-row { height: 110px; } }
'''

BAR_HTML = '''  <div class="partner-bar" id="partnerBar">
    <span class="pb-title">🎒 阿豆的夥伴</span>
    <div class="pb-slots" id="pbSlots"></div>
    <span class="pb-count" id="pbCount">0／3</span>
  </div>

'''

OVERLAY_HTML = '''<div class="cap-overlay hidden" id="capOverlay" aria-hidden="true">
  <div class="cap-stage" id="capStage">
    <img class="cap-creature" id="capCreature" src="" alt="">
    <img class="cap-capsule hidden" id="capCapsule" src="../images/{CAPS}" alt="收服膠囊">
    <div class="cap-bubble hidden" id="capBubble"></div>
    <div class="cap-banner hidden" id="capBanner">收服成功！</div>
  </div>
</div>
'''
