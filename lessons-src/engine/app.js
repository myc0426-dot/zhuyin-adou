/* 阿豆的注音課 第 1 課 */
(function () {
  "use strict";

  const PAGES = [
    { id: "welcome", title: "歡迎", speak: "嗨，阿豆！準備好了嗎？今天是第一課，我們要認識ㄅ、ㄆ、ㄇ。瑪奇瑪老師和波奇塔也來陪你。先來玩暖身遊戲，讓耳朵打開。" },
    { id: "listen", title: "聽了再動", speak: "暖身遊戲：聽了再動。瑪奇瑪老師會出示注音，阿豆要先把話聽完，聽到開始，再做動作。" },
    { id: "wood", title: "木頭人", speak: "接下來玩一二三木頭人。阿豆會走動，聽到木頭人就要站住。" },
    { id: "learn-bo", title: "認識ㄅ", speak: "先來認識ㄅ。這是ㄅ，包子的ㄅ，爸爸的ㄅ。" },
    { id: "learn-po", title: "認識ㄆ", speak: "再來認識ㄆ。這是ㄆ，拍球的ㄆ，蘋果的ㄆ。" },
    { id: "learn-mo", title: "認識ㄇ", speak: "最後是ㄇ。這是ㄇ，門的ㄇ，媽媽的ㄇ。" },
    { id: "learn-all", title: "一起認一認", speak: "阿豆，三個符號都在這裡。點一點，再聽一次。" },
    { id: "break", title: "動一動", speak: "阿豆、波奇塔，站起來動一動！跟著跳三下，轉一圈，然後坐好。" },
    { id: "quiz", title: "聽音辨識", speak: "現在瑪奇瑪老師要出題了。仔細聽，再點出正確的注音。" },
    { id: "stroke", title: "筆順描寫", speak: "來看筆順。先看怎麼寫，再用手指或滑鼠，沿著淡淡的字描一描。" },
    { id: "end", title: "下課", speak: "阿豆好棒！波奇塔也很高興。今天我們認識了ㄅ、ㄆ、ㄇ。記得跟爸爸一起寫作業單喔。" }
  ];

  const SYMBOLS = {
    bo: {
      key: "bo", ch: "ㄅ", color: "#E85D4C", n: 1,
      motto: "ㄅ像包子，也像左邊有小尖、右邊圓圓的小口袋。",
      phrase: "ㄅ、ㄅ，爸爸的ㄅ！",
      say: "這是ㄅ，包子的ㄅ，爸爸的ㄅ。",
      examples: [
        { emo: "🥟", word: "包子", sub: "圓圓的包子", say: "包子。包子的ㄅ。" },
        { emo: "👨", word: "爸爸", sub: "我家的爸爸", say: "爸爸。爸爸的ㄅ。" },
        { emo: "🥤", word: "杯子", sub: "喝水的杯子", say: "杯子。杯子的ㄅ。" }
      ],
      tips: ["從左上的短斜線起筆，帶到轉角，向右寫橫，再轉折向下彎，最後向左鉤。一筆完成。"],
      strokes: ["bo"]
    },
    po: {
      key: "po", ch: "ㄆ", color: "#3B8AD9", n: 2,
      motto: "ㄆ像上面一面小旗，下面交叉成一把叉，又像在拍球。",
      phrase: "ㄆ、ㄆ，拍球的ㄆ！",
      say: "這是ㄆ，拍球的ㄆ，蘋果的ㄆ。",
      examples: [
        { emo: "🏀", word: "拍球", sub: "拍一下球", say: "拍球。拍球的ㄆ。" },
        { emo: "🍎", word: "蘋果", sub: "紅紅的蘋果", say: "蘋果。蘋果的ㄆ。" },
        { emo: "💭", word: "泡泡", sub: "吹出的泡泡", say: "泡泡。泡泡的ㄆ。" }
      ],
      tips: [
        "第 1 筆：從左上起筆，帶到轉角後向右寫橫，再向左下長長地撇下去。",
        "第 2 筆：從左邊中間向右下畫一斜線，尾巴要穩穩收住，不要尖尖地捺出去（末筆不捺）。"
      ],
      strokes: ["po1", "po2"]
    },
    mo: {
      key: "mo", ch: "ㄇ", color: "#3EA36A", n: 2,
      motto: "ㄇ像一扇門，也像城門或隧道口。",
      phrase: "ㄇ、ㄇ，門的ㄇ！媽媽的ㄇ！",
      say: "這是ㄇ，門的ㄇ，媽媽的ㄇ。",
      examples: [
        { emo: "🚪", word: "門", sub: "進進出出的門", say: "門。門的ㄇ。" },
        { emo: "👩", word: "媽媽", sub: "我家的媽媽", say: "媽媽。媽媽的ㄇ。" },
        { emo: "🧢", word: "帽子", sub: "戴在頭上", say: "帽子。帽子的ㄇ。" }
      ],
      tips: [
        "第 1 筆：先寫左邊的一豎，由上往下。",
        "第 2 筆：從左邊這一豎的頭頂接上去，向右寫一橫，再轉折向下寫右邊的一豎。右邊要平平收筆、不要鉤（末筆不鉤）。"
      ],
      strokes: ["mo1", "mo2"]
    }
  };

  const LISTEN_ROUNDS = [
    { act: "拍拍手", say: "阿豆，聽到ㄅ就拍手。開始！", pose: "wave", sym: "bo" },
    { act: "摸摸頭", say: "阿豆，聽到ㄆ就摸摸頭。開始！", pose: "idle", sym: "po" },
    { act: "舉舉手", say: "阿豆，聽到ㄇ就舉舉手。開始！", pose: "wave", sym: "mo" }
  ];

  const QUIZ_BANK = [
    { ans: "bo", say: "ㄅ，爸爸的ㄅ。", label: "ㄅ" },
    { ans: "bo", say: "包子。是哪一個音開頭呢？", label: "包子" },
    { ans: "bo", say: "杯子。是哪一個音開頭呢？", label: "杯子" },
    { ans: "po", say: "ㄆ，拍球的ㄆ。", label: "ㄆ" },
    { ans: "po", say: "蘋果。是哪一個音開頭呢？", label: "蘋果" },
    { ans: "po", say: "泡泡。是哪一個音開頭呢？", label: "泡泡" },
    { ans: "mo", say: "ㄇ，媽媽的ㄇ。", label: "ㄇ" },
    { ans: "mo", say: "帽子。是哪一個音開頭呢？", label: "帽子" },
    { ans: "mo", say: "門。是哪一個音開頭呢？", label: "門" }
  ];

  const NEXT_KEYS = ["fo", "de", "te"];

  function glyphSvg(key, opts) {
    opts = opts || {};
    const g = ZH.glyphs[key];
    if (!g) return "";
    const fill = opts.fill || "#24343C";
    return `<svg class="glyph" viewBox="${ZH.vb}" focusable="false"><path d="${g.d}" fill="${fill}"/></svg>`;
  }

  /* ---------- state ---------- */
  let pageIndex = 0;
  let stars = 0;
  let lastSpeak = "";
  let voicesReady = false;
  let preferredVoice = null;
  let currentAudio = null;
  let lessonTimerOn = false;
  let lessonRemain = 20 * 60;
  let lessonTimerId = null;
  let audioCtx = null;

  let listenRound = 0;
  let listenCanAct = false;
  let listenAwarded = [false, false, false];
  let listenStarted = false;

  let woodRound = 0;
  let woodCanFreeze = false;
  let woodAwarded = [false, false];
  let woodTimer = null;

  let breakTimer = null;
  let breakLeft = 60;
  let breakRunning = false;

  let quiz = [];
  let quizI = 0;
  let quizLocked = false;
  let quizAwarded = false;
  let quizStarted = false;

  let strokeKey = "bo";
  let strokeAnimTimer = null;
  let tracedDone = { bo: false, po: false, mo: false };
  let drawing = false;

  /* ---------- helpers ---------- */
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));

  function addStar(n) {
    n = n == null ? 1 : n;
    stars += n;
    $("#starCount").textContent = String(stars);
  }

  const AUDIO_MAP = window.ZHUYIN_AUDIO_MAP || {};

  function pickVoice() {
    const vs = window.speechSynthesis ? speechSynthesis.getVoices() : [];
    const prefer = (fn) => vs.find(fn);
    return prefer((v) => /zh-TW/i.test(v.lang) && /Google|Microsoft|Hanhan|Yating|HsiaoChen|HsiaoYu|Zhiyu|YunJhe/i.test(v.name))
      || prefer((v) => v.lang === "zh-TW" || v.lang === "zh-Hant-TW" || v.lang === "zh_TW")
      || prefer((v) => /Taiwan|台灣|臺灣|Hanhan|Yating|HsiaoChen/i.test(v.name + " " + v.lang))
      || prefer((v) => /^zh/i.test(v.lang))
      || null;
  }

  function refreshVoice() {
    preferredVoice = pickVoice();
    voicesReady = true;
  }

  function stopSpeech() {
    if (currentAudio) {
      try {
        currentAudio.onended = null;
        currentAudio.onerror = null;
        currentAudio.pause();
        currentAudio.removeAttribute("src");
        currentAudio.load();
      } catch (e) { /* ignore */ }
      currentAudio = null;
    }
    if (window.speechSynthesis) {
      try { speechSynthesis.cancel(); } catch (e) { /* ignore */ }
    }
  }

  function speakFallback(text, opts) {
    opts = opts || {};
    if (!text || !window.speechSynthesis) {
      if (opts.onend) setTimeout(opts.onend, 400);
      return;
    }
    try { speechSynthesis.cancel(); } catch (e) { /* ignore */ }
    const u = new SpeechSynthesisUtterance(text);
    if (!preferredVoice) refreshVoice();
    if (preferredVoice) u.voice = preferredVoice;
    u.lang = (preferredVoice && preferredVoice.lang) || "zh-TW";
    u.rate = opts.rate || 0.9;
    u.pitch = opts.pitch || 1.05;
    u.volume = 1;
    u.onend = function () { if (opts.onend) opts.onend(); };
    u.onerror = function () { if (opts.onend) opts.onend(); };
    speechSynthesis.speak(u);
  }

  function speak(text, opts) {
    opts = opts || {};
    lastSpeak = text || lastSpeak;
    if (!text) {
      if (opts.onend) setTimeout(opts.onend, 400);
      return;
    }
    stopSpeech();
    const src = AUDIO_MAP[text];
    if (!src) {
      speakFallback(text, opts);
      return;
    }
    const a = new Audio(src);
    currentAudio = a;
    const finished = function (useFallback) {
      if (currentAudio === a) currentAudio = null;
      if (useFallback) speakFallback(text, opts);
      else if (opts.onend) opts.onend();
    };
    a.onended = function () { finished(false); };
    a.onerror = function () { finished(true); };
    const play = a.play();
    if (play && play.catch) {
      play.catch(function () { finished(true); });
    }
  }

  function replay() {
    if (lastSpeak) speak(lastSpeak);
  }

  function unlockAudio() {
    try {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      if (!audioCtx) audioCtx = new AC();
      if (audioCtx.state === "suspended") audioCtx.resume();
    } catch (e) { /* ignore */ }
    // Warm the audio element path with a user gesture so later autoplay is allowed.
    if (lastSpeak && AUDIO_MAP[lastSpeak]) {
      try {
        const warm = new Audio(AUDIO_MAP[lastSpeak]);
        warm.muted = true;
        const p = warm.play();
        if (p && p.then) p.then(function () { warm.pause(); }).catch(function () { /* ignore */ });
      } catch (e) { /* ignore */ }
    }
    if (window.speechSynthesis) {
      refreshVoice();
    }
  }

  function tone(freq, dur, type, gain) {
    if (!audioCtx) return;
    const t = audioCtx.currentTime;
    const o = audioCtx.createOscillator();
    const g = audioCtx.createGain();
    o.type = type || "sine";
    o.frequency.setValueAtTime(freq, t);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(gain || 0.12, t + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(audioCtx.destination);
    o.start(t); o.stop(t + dur + 0.02);
  }

  function ding(ok) {
    if (!audioCtx) unlockAudio();
    if (!audioCtx) return;
    if (ok) {
      tone(523.25, 0.16, "sine", 0.14);
      setTimeout(function () { tone(659.25, 0.16, "sine", 0.14); }, 90);
      setTimeout(function () { tone(783.99, 0.28, "sine", 0.16); }, 180);
    } else {
      tone(220, 0.18, "triangle", 0.06);
    }
  }

  /* ---------- navigation ---------- */
  function showPage(i, opts) {
    opts = opts || {};
    if (i < 0 || i >= PAGES.length) return;
    // cleanup leaving
    leavePage(PAGES[pageIndex].id);
    pageIndex = i;
    const p = PAGES[i];
    $$(".screen").forEach(function (el) { el.classList.remove("active"); });
    const sc = $("#sc-" + p.id);
    if (sc) sc.classList.add("active");
    $("#progressLabel").textContent = "第 " + (i + 1) + "／" + PAGES.length + " 步　" + p.title;
    $("#progressFill").style.width = ((i) / (PAGES.length - 1) * 100) + "%";
    $("#btnPrev").disabled = i === 0;
    $("#btnNext").disabled = i === PAGES.length - 1;
    enterPage(p.id, opts);
    if (!opts.silent) {
      lastSpeak = p.speak;
      // slight delay so UI paints first
      setTimeout(function () { speak(p.speak); }, 250);
    } else {
      lastSpeak = p.speak;
    }
  }

  function leavePage(id) {
    stopSpeech();
    showPochitaPop(false);
    if (id === "wood") stopWood();
    if (id === "break") stopBreak(false);
    if (id === "stroke") stopStrokeAnim();
    if (id === "end") stopConfetti();
  }

  function enterPage(id, opts) {
    if (id === "listen") setupListen();
    if (id === "wood") setupWood();
    if (id === "break") setupBreak();
    if (id === "quiz") setupQuiz(opts && opts.silent);
    if (id === "stroke") setupStroke();
    if (id === "end") setupEnd();
  }

  /* ---------- timer ---------- */
  function setTimerVisible(on, start) {
    lessonTimerOn = on;
    $("#timerHud").classList.toggle("hidden", !on);
    $("#timerToggle").classList.toggle("on", on);
    $("#timerToggle").textContent = on ? "隱藏計時" : "顯示計時";
    if (on && start) startLessonTimer();
    if (!on) stopLessonTimer();
  }

  function startLessonTimer() {
    stopLessonTimer();
    lessonRemain = 20 * 60;
    renderLessonTimer();
    lessonTimerId = setInterval(function () {
      lessonRemain -= 1;
      renderLessonTimer();
      if (lessonRemain <= 0) {
        stopLessonTimer();
        lessonRemain = 0;
        renderLessonTimer();
      }
    }, 1000);
  }

  function stopLessonTimer() {
    if (lessonTimerId) { clearInterval(lessonTimerId); lessonTimerId = null; }
  }

  function renderLessonTimer() {
    const t = Math.max(0, lessonRemain);
    const m = Math.floor(t / 60), s = t % 60;
    $("#timerText").textContent = m + ":" + String(s).padStart(2, "0");
    const hud = $("#timerHud");
    hud.classList.toggle("warn", t > 0 && t <= 5 * 60);
    hud.classList.toggle("over", t <= 0);
  }

  /* ---------- welcome / learn screens ---------- */
  function buildLearnScreen(key) {
    const S = SYMBOLS[key];
    const el = $("#sc-learn-" + key);
    el.innerHTML =
      "<h2>認識　" + S.ch + "</h2>" +
      "<p class=\"motto\">" + S.motto + "</p>" +
      "<p class=\"phrase\">" + S.phrase + "</p>" +
      "<div class=\"learn-hero\">" +
      makimaHTML("makima-learn-" + key, S.ch, S.color) +
      "<div class=\"hero-glyph\" data-say=\"" + escapeAttr(S.say) + "\" role=\"button\" tabindex=\"0\" aria-label=\"聽 " + S.ch + "\">" +
        "<span class=\"badge-n\">" + S.n + " 畫</span>" +
        glyphSvg(key, { fill: S.color }) +
      "</div></div>" +
      "<div class=\"ex-grid\">" +
        S.examples.map(function (ex) {
          return "<button type=\"button\" class=\"ex-card\" data-say=\"" + escapeAttr(ex.say) + "\">" +
            "<div class=\"emo\">" + ex.emo + "</div><div class=\"w\">" + ex.word + "</div>" +
            "<div class=\"sub\">" + ex.sub + "</div></button>";
        }).join("") +
      "</div>" +
      "<p class=\"lead\">點符號或圖卡，就可以再聽一次。</p>";
    el.querySelector(".hero-glyph").addEventListener("click", function () { speak(S.say); });
    $$(".ex-card", el).forEach(function (b) {
      b.addEventListener("click", function () { speak(b.getAttribute("data-say")); });
    });
  }

  function escapeAttr(s) {
    return String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");
  }

  function buildSymGrid(container, keys, withPhrase) {
    container.innerHTML = keys.map(function (k) {
      const S = SYMBOLS[k];
      return "<button type=\"button\" class=\"sym-card\" data-k=\"" + k + "\">" +
        "<div class=\"gwrap\">" + glyphSvg(k, { fill: S.color }) + "</div>" +
        "<div class=\"name\">" + S.ch + (withPhrase ? "　" + S.phrase : "") + "</div></button>";
    }).join("");
    $$(".sym-card", container).forEach(function (b) {
      b.addEventListener("click", function () {
        const S2 = SYMBOLS[b.getAttribute("data-k")];
        speak(S2.say);
        setMakimaGlyph("makimaAll", S2.ch, S2.color);
      });
    });
  }

  /* ---------- 聽了再動 ---------- */
  function setupListen() {
    renderPills($("#listenPills"), 3, listenRound);
    $("#listenStatus").textContent = listenRound >= 3
      ? "阿豆的耳朵很厲害！可以按下一步囉。"
      : "按「開始這一題」，先把話聽完，再做動作。";
    $("#btnListenStart").disabled = listenRound >= 3;
    $("#btnListenDone").disabled = true;
    listenCanAct = false;
    listenStarted = false;
    setAdouPose($("#adouListen"), "idle");
    const upcoming = LISTEN_ROUNDS[Math.min(listenRound, LISTEN_ROUNDS.length - 1)];
    if (upcoming && upcoming.sym) {
      const S = SYMBOLS[upcoming.sym];
      setMakimaGlyph("makimaListen", S.ch, S.color);
    } else {
      setMakimaGlyph("makimaListen", "");
    }
    showPochitaPop(false);
  }

  function renderPills(el, n, cur) {
    el.innerHTML = "";
    for (let i = 0; i < n; i++) {
      const s = document.createElement("span");
      if (i < cur) s.className = "on";
      el.appendChild(s);
    }
  }

  function setAdouPose(el, pose) {
    if (!el) return;
    if (el.classList.contains("mascot-pic")) {
      el.className = "mascot-pic" + (pose ? " " + pose : "");
      return;
    }
    const pic = el.classList.contains("adou-pic") ? " adou-pic" : "";
    el.className = "adou" + pic + (pose ? " " + pose : "");
  }

  function makimaHTML(id, ch, color) {
    const style = color ? " style=\"color:" + color + "\"" : "";
    return "<div class=\"makima-holder\" id=\"" + id + "\">" +
      "<img src=\"images/makima.webp\" alt=\"瑪奇瑪老師\" width=\"287\" height=\"512\">" +
      "<span class=\"makima-card-glyph\"" + style + ">" + (ch || "") + "</span></div>";
  }

  function setMakimaGlyph(idOrEl, ch, color) {
    const el = typeof idOrEl === "string" ? $("#" + idOrEl) : idOrEl;
    if (!el) return;
    const g = el.querySelector(".makima-card-glyph");
    if (!g) return;
    g.textContent = ch || "";
    g.style.color = color || "#24343C";
  }

  function pochitaBuzz() {
    if (!audioCtx) unlockAudio();
    if (!audioCtx) return;
    [392, 523.25, 659.25].forEach(function (f, i) {
      setTimeout(function () { tone(f, 0.11, "square", 0.07); }, i * 85);
    });
  }

  function showPochitaPop(on) {
    const el = $("#pochitaPop");
    if (!el) return;
    if (!on) {
      el.classList.add("hidden");
      el.classList.remove("show");
      el.setAttribute("aria-hidden", "true");
      return;
    }
    el.classList.remove("hidden");
    el.classList.remove("show");
    void el.offsetWidth;
    el.classList.add("show");
    el.setAttribute("aria-hidden", "false");
    pochitaBuzz();
  }

  function startListenRound() {
    if (listenRound >= 3) return;
    const r = LISTEN_ROUNDS[listenRound];
    listenCanAct = false;
    listenStarted = true;
    $("#btnListenStart").disabled = true;
    $("#btnListenDone").disabled = false;
    $("#listenStatus").textContent = "先聽完……不要急著按喔。";
    setAdouPose($("#adouListen"), "idle");
    if (r.sym && SYMBOLS[r.sym]) setMakimaGlyph("makimaListen", SYMBOLS[r.sym].ch, SYMBOLS[r.sym].color);
    showPochitaPop(false);
    speak(r.say, {
      onend: function () {
        listenCanAct = true;
        $("#listenStatus").textContent = "現在可以「" + r.act + "」，然後按「我做好了」。";
        setAdouPose($("#adouListen"), r.pose);
      }
    });
  }

  function finishListenRound() {
    if (!listenStarted) {
      $("#listenStatus").textContent = "先按「開始這一題」，聽完再做喔。";
      speak("先按開始這一題，聽完再做喔。");
      return;
    }
    if (!listenCanAct) {
      $("#listenStatus").textContent = "還沒說完喔，阿豆再聽一次～";
      ding(false);
      speak("還沒說完喔，阿豆再聽一次。", { onend: function () { startListenRound(); } });
      return;
    }
    if (!listenAwarded[listenRound]) {
      listenAwarded[listenRound] = true;
      addStar(1);
      ding(true);
    }
    sparkleAt($("#btnListenDone"));
    showPochitaPop(true);
    listenRound += 1;
    listenStarted = false;
    listenCanAct = false;
    renderPills($("#listenPills"), 3, listenRound);
    if (listenRound >= 3) {
      $("#listenStatus").textContent = "太專心了！阿豆的耳朵有在聽。可以按下一步。";
      $("#btnListenStart").disabled = true;
      $("#btnListenDone").disabled = true;
      speak("太專心了！阿豆的耳朵有在聽。");
      setAdouPose($("#adouListen"), "jump");
    } else {
      $("#listenStatus").textContent = "很好！再來一題。";
      $("#btnListenStart").disabled = false;
      $("#btnListenDone").disabled = true;
      speak("很好，再來一題。");
      setAdouPose($("#adouListen"), "idle");
    }
  }

  /* ---------- 木頭人 ---------- */
  function setupWood() {
    renderPills($("#woodPills"), 2, woodRound);
    $("#woodStatus").textContent = woodRound >= 2
      ? "阿豆站住了！可以按下一步。"
      : "按「開始遊戲」，看著阿豆，準備站住！";
    $("#btnWoodStart").disabled = woodRound >= 2;
    $("#btnWoodFreeze").disabled = true;
    woodCanFreeze = false;
    setAdouPose($("#adouWood"), "idle");
    $("#woodCd").classList.add("hidden");
  }

  function stopWood() {
    if (woodTimer) { clearTimeout(woodTimer); woodTimer = null; }
    woodCanFreeze = false;
  }

  function startWoodRound() {
    if (woodRound >= 2) return;
    stopWood();
    $("#btnWoodStart").disabled = true;
    $("#btnWoodFreeze").disabled = true;
    woodCanFreeze = false;
    const adou = $("#adouWood");
    setAdouPose(adou, "walk walk-x");
    $("#woodStatus").textContent = "看著阿豆……準備好囉！";
    const nums = ["3", "2", "1", "木頭人！"];
    const says = ["3", "2", "1", "木頭人！"];
    let step = 0;
    const cd = $("#woodCd");
    function playStep() {
      if (step > 3) return;
      cd.classList.remove("hidden");
      cd.textContent = nums[step];
      const isLast = step === 3;
      speak(says[step], {
        onend: function () {
          if (isLast) {
            setAdouPose(adou, "frozen");
            woodCanFreeze = true;
            $("#btnWoodFreeze").disabled = false;
            $("#woodStatus").textContent = "站住！快按「我站住了」。";
            setTimeout(function () { cd.classList.add("hidden"); }, 600);
          } else {
            step += 1;
            woodTimer = setTimeout(playStep, 220);
          }
        }
      });
    }
    playStep();
  }

  function finishWoodRound() {
    if (!woodCanFreeze) {
      $("#woodStatus").textContent = "還沒說木頭人喔，再等一等。";
      speak("還沒說木頭人喔，再等一等。");
      ding(false);
      return;
    }
    if (!woodAwarded[woodRound]) {
      woodAwarded[woodRound] = true;
      addStar(1);
      ding(true);
    }
    sparkleAt($("#btnWoodFreeze"));
    showPochitaPop(true);
    woodRound += 1;
    woodCanFreeze = false;
    renderPills($("#woodPills"), 2, woodRound);
    $("#btnWoodFreeze").disabled = true;
    if (woodRound >= 2) {
      $("#woodStatus").textContent = "阿豆站住了，真專心！可以按下一步。";
      $("#btnWoodStart").disabled = true;
      speak("阿豆站住了，真專心！");
    } else {
      $("#woodStatus").textContent = "很棒！再玩一次。";
      $("#btnWoodStart").disabled = false;
      setAdouPose($("#adouWood"), "idle");
      speak("很棒，再玩一次。");
    }
  }

  /* ---------- 動一動 ---------- */
  function setupBreak() {
    breakLeft = 60;
    breakRunning = false;
    renderBreak();
    $("#breakStatus").textContent = "按「開始動一動」，跟阿豆和波奇塔一起跳！";
    poseBreak("idle");
    $("#btnBreakStart").disabled = false;
  }

  function renderBreak() {
    $("#breakSec").textContent = String(Math.max(0, breakLeft));
    const circ = 2 * Math.PI * 44;
    $("#breakArc").style.strokeDasharray = String(circ);
    $("#breakArc").style.strokeDashoffset = String(circ * (1 - breakLeft / 60));
  }

  function startBreak() {
    stopBreak(false);
    breakLeft = 60;
    breakRunning = true;
    renderBreak();
    $("#btnBreakStart").disabled = true;
    $("#breakStatus").textContent = "跳三下……";
    playBreakAnim();
    breakTimer = setInterval(function () {
      breakLeft -= 1;
      renderBreak();
      if (breakLeft <= 0) {
        stopBreak(true);
      }
    }, 1000);
  }

  function poseBreak(pose) {
    setAdouPose($("#adouBreak"), pose);
    setAdouPose($("#pochitaBreak"), pose);
  }

  function playBreakAnim() {
    poseBreak("jump");
    speak("跳三下！");
    setTimeout(function () {
      if (!breakRunning) return;
      $("#breakStatus").textContent = "轉一圈……";
      poseBreak("spin");
      speak("轉一圈！");
    }, 2300);
    setTimeout(function () {
      if (!breakRunning) return;
      $("#breakStatus").textContent = "很好，慢慢坐好。還可以再跟著做一次。";
      poseBreak("idle");
      speak("很好，慢慢坐好。");
    }, 3800);
    setTimeout(function loop() {
      if (!breakRunning) return;
      poseBreak("jump");
      setTimeout(function () {
        if (!breakRunning) return;
        poseBreak("spin");
        setTimeout(function () {
          if (!breakRunning) return;
          poseBreak("idle");
          setTimeout(loop, 1600);
        }, 1200);
      }, 2300);
    }, 7000);
  }

  function stopBreak(finished) {
    if (breakTimer) { clearInterval(breakTimer); breakTimer = null; }
    breakRunning = false;
    if (finished) {
      breakLeft = 0;
      renderBreak();
      $("#breakStatus").textContent = "時間到了，阿豆坐好，準備下一關！";
      poseBreak("idle");
      speak("時間到了，阿豆坐好，準備下一關！");
    }
  }

  function finishBreak() {
    stopBreak(false);
    poseBreak("idle");
    $("#breakStatus").textContent = "坐好了，真乖。可以按下一步。";
    speak("坐好了，真乖。");
    $("#btnBreakStart").disabled = false;
  }

  /* ---------- 聽音辨識 ---------- */
  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function setupQuiz(silent) {
    if (!quizStarted) {
      const by = { bo: [], po: [], mo: [] };
      QUIZ_BANK.forEach(function (q) { by[q.ans].push(q); });
      quiz = shuffle(shuffle(by.bo).slice(0, 2).concat(shuffle(by.po).slice(0, 2), shuffle(by.mo).slice(0, 2)));
      quizI = 0;
      quizStarted = true;
    }
    renderQuizRound(silent);
  }

  function renderQuizRound(silent) {
    const q = quiz[quizI];
    quizLocked = false;
    quizAwarded = false;
    $("#quizPrompt").textContent = "第 " + (quizI + 1) + " 題／6 題";
    $("#quizFb").textContent = "";
    $("#quizFb").className = "feedback";
    setMakimaGlyph("makimaQuiz", "");
    showPochitaPop(false);
    const keys = shuffle(["bo", "po", "mo"]);
    $("#quizChoices").innerHTML = keys.map(function (k) {
      const S = SYMBOLS[k];
      return "<button type=\"button\" class=\"choice\" data-k=\"" + k + "\">" +
        "<div class=\"gwrap\">" + glyphSvg(k, { fill: S.color }) + "</div>" +
        "<div class=\"name\" style=\"font-size:24px;font-weight:800;margin-top:6px\">" + S.ch + "</div></button>";
    }).join("");
    $$(".choice").forEach(function (b) {
      b.addEventListener("click", function () { onQuizPick(b); });
    });
    lastSpeak = q.say;
    if (!silent) setTimeout(function () { speak(q.say); }, 350);
  }

  function onQuizPick(btn) {
    if (quizLocked) return;
    const k = btn.getAttribute("data-k");
    const q = quiz[quizI];
    if (k === q.ans) {
      quizLocked = true;
      btn.classList.add("correct");
      $("#quizFb").textContent = "答對了！阿豆真厲害！";
      $("#quizFb").className = "feedback ok";
      showPochitaPop(true);
      if (!quizAwarded) { quizAwarded = true; addStar(1); }
      ding(true);
      sparkleAt(btn);
      speak("答對了！阿豆真厲害！", {
        onend: function () {
          setTimeout(function () {
            if (quizI < quiz.length - 1) {
              quizI += 1;
              renderQuizRound(false);
            } else {
              $("#quizFb").textContent = "6 題都完成了！可以按下一步看筆順。";
              showPochitaPop(true);
              speak("都完成了，阿豆好棒！可以看筆順了。");
            }
          }, 500);
        }
      });
    } else {
      btn.classList.add("wrong");
      $("#quizFb").textContent = "再聽一次，沒關係。";
      $("#quizFb").className = "feedback no";
      ding(false);
      speak("再聽一次，沒關係。" + q.say);
      setTimeout(function () { btn.classList.remove("wrong"); }, 450);
    }
  }

  /* ---------- 筆順 ---------- */
  function setupStroke() {
    const tabs = $("#strokeTabs");
    tabs.innerHTML = ["bo", "po", "mo"].map(function (k) {
      const S = SYMBOLS[k];
      return "<button type=\"button\" class=\"tab" + (k === strokeKey ? " on" : "") + "\" data-k=\"" + k + "\" style=\"color:" + (k === strokeKey ? "#fff" : S.color) + "\">" +
        S.ch + "</button>";
    }).join("");
    $$(".tab", tabs).forEach(function (b) {
      b.addEventListener("click", function () { selectStroke(b.getAttribute("data-k")); });
    });
    selectStroke(strokeKey, true);
  }

  function selectStroke(key, first) {
    strokeKey = key;
    $$("#strokeTabs .tab").forEach(function (b) {
      const on = b.getAttribute("data-k") === key;
      b.classList.toggle("on", on);
      const S = SYMBOLS[b.getAttribute("data-k")];
      b.style.color = on ? "#fff" : S.color;
      b.textContent = S.ch;
    });
    const S = SYMBOLS[key];
    $("#strokeTips").innerHTML = S.tips.map(function (t, i) {
      return "<div><b>" + (S.n === 1 ? "筆順" : "第 " + (i + 1) + " 筆") + "：</b>" + t + "</div>";
    }).join("");
    buildStrokeStage(key);
    setupTraceCanvas(key);
    if (!first) speak("來看 " + S.ch + " 的筆順。" + S.tips[0]);
    setTimeout(function () { playStrokeAnim(key); }, first ? 400 : 200);
  }

  function tianSvg() {
    return `<svg class="tian" viewBox="0 0 200 200" aria-hidden="true">
      <rect x="8" y="8" width="184" height="184" fill="none" stroke="#d8cfc0" stroke-width="2"/>
      <line x1="100" y1="8" x2="100" y2="192" stroke="#e8e0d4" stroke-width="1.2" stroke-dasharray="6 6"/>
      <line x1="8" y1="100" x2="192" y2="100" stroke="#e8e0d4" stroke-width="1.2" stroke-dasharray="6 6"/>
    </svg>`;
  }

  function buildStrokeStage(key) {
    const S = SYMBOLS[key];
    const parts = [];
    parts.push('<svg id="strokeSvg" viewBox="0 0 200 200">');
    parts.push('<rect x="0" y="0" width="200" height="200" fill="#fff"/>');
    parts.push('<rect x="8" y="8" width="184" height="184" fill="none" stroke="#d8cfc0" stroke-width="2"/>');
    parts.push('<line x1="100" y1="8" x2="100" y2="192" stroke="#e8e0d4" stroke-width="1.2" stroke-dasharray="6 6"/>');
    parts.push('<line x1="8" y1="100" x2="192" y2="100" stroke="#e8e0d4" stroke-width="1.2" stroke-dasharray="6 6"/>');
    // ghost
    parts.push('<path d="' + ZH.glyphs[key].d + '" fill="rgba(36,52,60,0.07)"/>');
    parts.push("<defs>");
    S.strokes.forEach(function (sk, i) {
      const st = ZH.strokes[sk];
      parts.push('<mask id="msk' + i + '"><rect width="200" height="200" fill="black"/>');
      parts.push('<path class="rev" data-i="' + i + '" d="' + st.c + '" fill="none" stroke="white" stroke-width="' + (st.w * 1.35) + '" stroke-linecap="round" stroke-linejoin="round"/></mask>');
    });
    parts.push("</defs>");
    S.strokes.forEach(function (sk, i) {
      const st = ZH.strokes[sk];
      parts.push('<path class="sfill" data-i="' + i + '" d="' + st.f + '" fill="' + S.color + '" mask="url(#msk' + i + ')"/>');
    });
    // pen tip
    parts.push('<circle id="penTip" r="6" fill="#F0B429" stroke="#24343C" stroke-width="1.5" opacity="0"/>');
    parts.push("</svg>");
    $("#strokeStage").innerHTML = parts.join("");
  }

  let strokeAnimCancel = false;
  function stopStrokeAnim() {
    strokeAnimCancel = true;
    if (strokeAnimTimer) { clearTimeout(strokeAnimTimer); strokeAnimTimer = null; }
  }

  function playStrokeAnim(key) {
    stopStrokeAnim();
    strokeAnimCancel = false;
    const S = SYMBOLS[key];
    const svg = $("#strokeSvg");
    if (!svg) return;
    const revs = $$(".rev", svg);
    revs.forEach(function (p) {
      const len = p.getTotalLength();
      const extra = Number(p.getAttribute("stroke-width") || 20);
      p.removeAttribute("style");
      p.setAttribute("stroke-dasharray", String(len));
      p.setAttribute("stroke-dashoffset", String(len + extra));
    });
    const tip = $("#penTip");
    if (tip) tip.setAttribute("opacity", "0");
    let i = 0;
    function run() {
      if (strokeAnimCancel) return;
      if (i >= revs.length) {
        if (tip) tip.setAttribute("opacity", "0");
        return;
      }
      const p = revs[i];
      const st = ZH.strokes[S.strokes[i]];
      const len = p.getTotalLength();
      const extra = Number(p.getAttribute("stroke-width") || 20);
      const dur = Math.max(1.2, Math.min(2.8, len / 80));
      if (tip) {
        tip.setAttribute("opacity", "1");
        tip.setAttribute("cx", st.s[0]);
        tip.setAttribute("cy", st.s[1]);
      }
      const t0 = performance.now();
      function tick(now) {
        if (strokeAnimCancel) return;
        const t = Math.min(1, (now - t0) / (dur * 1000));
        const ease = t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
        p.setAttribute("stroke-dashoffset", String((len + extra) * (1 - ease)));
        try {
          const pt = p.getPointAtLength(len * ease);
          if (tip) { tip.setAttribute("cx", pt.x); tip.setAttribute("cy", pt.y); }
        } catch (e) { /* ignore */ }
        if (t < 1) requestAnimationFrame(tick);
        else {
          i += 1;
          strokeAnimTimer = setTimeout(run, 260);
        }
      }
      requestAnimationFrame(tick);
    }
    strokeAnimTimer = setTimeout(run, 160);
  }

  /* canvas trace */
  function setupTraceCanvas(key) {
    const cvs = $("#traceCanvas");
    const ctx = cvs.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const css = 340;
    // keep attribute size, scale to backing store already 680; draw in 200 space mapped to canvas
    drawTraceGhost(ctx, key);
    cvs.onpointerdown = function (e) {
      e.preventDefault();
      cvs.setPointerCapture(e.pointerId);
      drawing = true;
      const p = canvPos(cvs, e);
      ctx.strokeStyle = SYMBOLS[key].color;
      ctx.lineWidth = 14;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
    };
    cvs.onpointermove = function (e) {
      if (!drawing) return;
      e.preventDefault();
      const p = canvPos(cvs, e);
      ctx.lineTo(p.x, p.y);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
    };
    function endDraw(e) {
      if (!drawing) return;
      drawing = false;
      try { if (e) cvs.releasePointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    }
    cvs.onpointerup = endDraw;
    cvs.onpointercancel = endDraw;
    cvs.onpointerleave = endDraw;
  }

  function canvPos(cvs, e) {
    const r = cvs.getBoundingClientRect();
    return {
      x: (e.clientX - r.left) * (cvs.width / r.width),
      y: (e.clientY - r.top) * (cvs.height / r.height)
    };
  }

  function drawTraceGhost(ctx, key) {
    const w = ctx.canvas.width, h = ctx.canvas.height;
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "#fff";
    ctx.fillRect(0, 0, w, h);
    // 田字格
    ctx.save();
    ctx.strokeStyle = "#d8cfc0";
    ctx.lineWidth = 3;
    ctx.strokeRect(16, 16, w - 32, h - 32);
    ctx.setLineDash([10, 10]);
    ctx.strokeStyle = "#e8e0d4";
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(w / 2, 16); ctx.lineTo(w / 2, h - 16); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(16, h / 2); ctx.lineTo(w - 16, h / 2); ctx.stroke();
    ctx.restore();
    // ghost glyph in 200 viewBox -> canvas
    ctx.save();
    const pad = 16;
    const scale = (w - pad * 2) / 200;
    ctx.translate(pad, pad);
    ctx.scale(scale, scale);
    const path = new Path2D(ZH.glyphs[key].d);
    ctx.fillStyle = "rgba(36,52,60,0.14)";
    ctx.fill(path);
    ctx.restore();
  }

  function clearTrace() {
    const cvs = $("#traceCanvas");
    drawTraceGhost(cvs.getContext("2d"), strokeKey);
  }

  function finishTrace() {
    if (!tracedDone[strokeKey]) {
      tracedDone[strokeKey] = true;
      addStar(1);
      ding(true);
    }
    sparkleAt($("#btnTraceDone"));
    const S = SYMBOLS[strokeKey];
    speak("寫好了，阿豆真棒！" + S.ch + "是 " + S.n + " 畫。");
    $("#strokeTips").insertAdjacentHTML("afterbegin", "<div style=\"color:#237a3e;font-weight:800\">寫好了，真棒！</div>");
  }

  /* ---------- ending ---------- */
  let confettiTimer = null;
  function setupEnd() {
    $("#endStars").textContent = "今天得到 " + stars + " 顆星星";
    buildSymGrid($("#endSyms"), ["bo", "po", "mo"], false);
    $("#nextPreview").innerHTML = NEXT_KEYS.map(function (k) {
      return "<div class=\"mini\">" + glyphSvg(k, { fill: "#24343C" }) + "</div>";
    }).join("");
    startConfetti();
    setAdouPose($("#adouEnd"), "jump");
    setTimeout(function () { setAdouPose($("#adouEnd"), "idle wave"); }, 2300);
  }

  function startConfetti() {
    stopConfetti();
    const c = $("#confetti");
    const ctx = c.getContext("2d");
    function resize() { c.width = innerWidth; c.height = innerHeight; }
    resize();
    const colors = ["#E85D4C", "#F0B429", "#3EA36A", "#3B8AD9", "#E06A3A", "#fff"];
    const bits = [];
    for (let i = 0; i < 80; i++) {
      bits.push({
        x: Math.random() * c.width,
        y: -20 - Math.random() * c.height,
        s: 6 + Math.random() * 10,
        v: 1.2 + Math.random() * 3,
        rot: Math.random() * 6,
        vr: (Math.random() - 0.5) * 0.2,
        color: colors[i % colors.length]
      });
    }
    let frames = 0;
    function tick() {
      ctx.clearRect(0, 0, c.width, c.height);
      bits.forEach(function (b) {
        b.y += b.v; b.rot += b.vr;
        if (b.y > c.height + 20) b.y = -20;
        ctx.save();
        ctx.translate(b.x, b.y);
        ctx.rotate(b.rot);
        ctx.fillStyle = b.color;
        ctx.fillRect(-b.s / 2, -b.s / 3, b.s, b.s * 0.6);
        ctx.restore();
      });
      frames += 1;
      if (frames < 60 * 8) confettiTimer = requestAnimationFrame(tick);
      else ctx.clearRect(0, 0, c.width, c.height);
    }
    confettiTimer = requestAnimationFrame(tick);
  }

  function stopConfetti() {
    if (confettiTimer) { cancelAnimationFrame(confettiTimer); confettiTimer = null; }
    const c = $("#confetti");
    if (c) c.getContext("2d").clearRect(0, 0, c.width, c.height);
  }

  function sparkleAt(el) {
    if (!el) return;
    const r = el.getBoundingClientRect();
    for (let i = 0; i < 6; i++) {
      const s = document.createElement("div");
      s.className = "star-burst";
      s.textContent = "⭐";
      s.style.position = "fixed";
      s.style.left = (r.left + r.width / 2 + (Math.random() - 0.5) * 80) + "px";
      s.style.top = (r.top + r.height / 2 + (Math.random() - 0.5) * 30) + "px";
      s.style.zIndex = "50";
      s.style.animationDelay = (i * 0.05) + "s";
      document.body.appendChild(s);
      setTimeout(function () { s.remove(); }, 900);
    }
  }

  /* ---------- init ---------- */
  function init() {
    $("#welcomeGlyphs").innerHTML = ["bo", "po", "mo"].map(function (k) {
      return "<div class=\"mini\">" + glyphSvg(k, { fill: SYMBOLS[k].color }) + "</div>";
    }).join("");
    buildLearnScreen("bo");
    buildLearnScreen("po");
    buildLearnScreen("mo");
    buildSymGrid($("#allSyms"), ["bo", "po", "mo"], false);

    $("#btnStart").addEventListener("click", function () {
      unlockAudio();
      const wantTimer = $("#optTimer").checked;
      setTimerVisible(wantTimer, true);
      showPage(1);
    });
    $("#optTimer").addEventListener("change", function () {
      // only toggles preference before start; after start the header button is used
    });
    $("#timerToggle").addEventListener("click", function () {
      const on = !lessonTimerOn;
      setTimerVisible(on, on && pageIndex > 0);
    });

    $("#btnPrev").addEventListener("click", function () { showPage(pageIndex - 1, { silent: true }); });
    $("#btnNext").addEventListener("click", function () { unlockAudio(); showPage(pageIndex + 1); });
    $("#btnSpeak").addEventListener("click", function () { unlockAudio(); replay(); });

    $("#btnListenStart").addEventListener("click", function () { unlockAudio(); startListenRound(); });
    $("#btnListenDone").addEventListener("click", finishListenRound);
    $("#btnWoodStart").addEventListener("click", function () { unlockAudio(); startWoodRound(); });
    $("#btnWoodFreeze").addEventListener("click", finishWoodRound);
    $("#btnBreakStart").addEventListener("click", function () { unlockAudio(); startBreak(); });
    $("#btnBreakDone").addEventListener("click", finishBreak);
    $("#btnReplayStroke").addEventListener("click", function () { playStrokeAnim(strokeKey); });
    $("#btnClearTrace").addEventListener("click", clearTrace);
    $("#btnTraceDone").addEventListener("click", finishTrace);
    $("#btnRestart").addEventListener("click", function () {
      // reset some progress but keep it simple: reload
      location.href = location.pathname;
    });

    if (window.speechSynthesis) {
      refreshVoice();
      speechSynthesis.addEventListener("voiceschanged", refreshVoice);
    }

    // deep-link for screenshots / dad bookmark
    const q = new URLSearchParams(location.search);
    const page = q.get("page");
    if (page) {
      const idx = PAGES.findIndex(function (p) { return p.id === page; });
      if (idx >= 0) showPage(idx, { silent: true });
    } else {
      showPage(0, { silent: true });
      lastSpeak = PAGES[0].speak;
    }

    // prevent iOS bounce on canvas
    document.addEventListener("touchmove", function (e) {
      if (e.target === $("#traceCanvas")) e.preventDefault();
    }, { passive: false });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
