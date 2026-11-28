#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build lesson02/ lesson03/ lesson04/ from the lesson-1 engine + lessons.py.

python3 lessons-src/build.py            # all lessons
python3 lessons-src/build.py 3          # one lesson
Audio: edge-tts zh-TW-HsiaoChenNeural, rate -10%, pitch +5Hz. Isolated sounds are the
注音 symbol itself (never 玻/坡/摸-style substitutes). Existing non-empty mp3s are kept.
"""
from __future__ import annotations
import asyncio, base64, hashlib, html, json, re, subprocess, sys, tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent
REPO = SRC.parent
ENG = SRC / "engine"
# Same Noto Sans CJK TC Regular+Bold setup as lesson 1 (family "LessonTC").
NOTO_REG = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
NOTO_BOLD = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
NOTO_TC_INDEX = 3  # Noto Sans CJK TC inside the official TTC
VOICE, RATE, PITCH = "zh-TW-HsiaoChenNeural", "-10%", "+5Hz"
sys.path.insert(0, str(SRC))
from lessons import SYM, QUIZ_WORDS, PAIRS, TEAM, LESSONS, NUM_ZH, CAPSULE  # noqa: E402
import partner_js as PJ  # noqa: E402

def lesson_team(C):
    return C.get("team") or TEAM


def _swap_cast_names(text, cfg):
    """Replace lesson-1 names without doubling 老師 when the teacher is already 瑪奇瑪老師."""
    text = text.replace("瑪奇瑪老師", "<<<TEACHER>>>").replace("瑪奇瑪", "<<<TEACHER>>>").replace("波奇塔", "<<<BUDDY>>>")
    return text.replace("<<<TEACHER>>>", cfg["teacher"]["name"]).replace("<<<BUDDY>>>", cfg["buddy"]["name"])




STROKES = json.loads((SRC / "data" / "strokes.json").read_text(encoding="utf-8"))
WOOD_INTRO = "接下來玩一二三木頭人。阿豆會走動，聽到木頭人就要站住。"
STROKE_INTRO = "來看筆順。先看怎麼寫，再用手指或滑鼠，沿著淡淡的字描一描。"
RETRY = "再聽一次，沒關係。"


def sym_obj(k):
    s = SYM[k]; g = STROKES["glyphs"][k]
    return dict(key=k, ch=s["ch"], color=s["color"], n=len(g["strokes"]), motto=s["motto"], phrase=s["phrase"], say=s["say"],
                examples=[dict(emo=e, word=w, sub=sub, say=say) for e, w, sub, say in s["examples"]],
                tips=s["tips"], strokes=g["strokes"])


def build_config(n):
    C = LESSONS[n]; keys = C["keys"]
    symbols = {k: sym_obj(k) for k in keys}
    for k, s in symbols.items():
        assert len(s["tips"]) == s["n"], (k, len(s["tips"]), s["n"])
    pages = [dict(id="welcome", title="歡迎", speak=C["welcome"]),
             dict(id="listen", title="聽了再動", speak=C["listen_intro"]),
             dict(id="wood", title="木頭人", speak=WOOD_INTRO)]
    if C.get("groups"):
        for i, g in enumerate(C["groups"]):
            pages.append(dict(id=f"learn-g{i}", title=C["group_title"][i], speak=C["group_speak"][i]))
        learn_keys = []
    else:
        for k, sp in zip(keys, C["learn_speak"]):
            pages.append(dict(id=f"learn-{k}", title="認識" + SYM[k]["ch"], speak=sp))
        learn_keys = keys
    pages += [dict(id="learn-all", title="一起認一認", speak=C["learn_all"]),
              dict(id="break", title="動一動", speak=C["brk"]),
              dict(id="quiz", title="聽音辨識", speak=C["quiz_intro"]),
              dict(id="stroke", title="筆順描寫", speak=STROKE_INTRO),
              dict(id="end", title="下課", speak=C["end"])]
    assert len(pages) == 11
    listen = [dict(act=a, say=s, pose=p, sym=k) for a, s, p, k in C["listen"]]
    quiz = []
    for k in keys:
        ch = SYM[k]["ch"]; w0, ws = QUIZ_WORDS[k]
        quiz.append(dict(ans=k, say=f"{ch}，{w0}的{ch}。", label=ch))
        for w in ws:
            quiz.append(dict(ans=k, say=f"{w}。是哪一個音開頭呢？", label=w))
    cfg = dict(n=n, keys=keys, learnKeys=learn_keys, groups=C.get("groups") or [], pages=pages, symbols=symbols,
               listen=listen, quiz=quiz, quizPer=C["quiz_per"], pairs={k: PAIRS.get(k) for k in keys},
               next=C["next_keys"], teacher=lesson_team(C)["teacher"], buddy=lesson_team(C)["buddy"])
    if C.get("partners"):
        ords = ["第一", "第二", "第三"]
        ps = []
        for i, p in enumerate(C["partners"]):
            q = dict(p)
            q["appear"] = f"哇！{p['name']}出現了！阿豆，把它收服吧！"
            q["joined"] = f"{p['name']}成為阿豆的夥伴了！"
            q["help"] = f"{ords[i]}關完成！{p['name']}出來幫阿豆加油！"
            ps.append(q)
        cfg.update(partners=ps, mode=C["mode"], capsule=CAPSULE, avatar=lesson_team(C)["avatar"])
    return cfg


def engine_fixed_lines(app_src):
    out = set(re.findall(r'speak\("([^"]+)"', app_src))
    out |= {"3", "2", "1", "木頭人！"}
    return out


def all_lines(cfg, app_src):
    L = set(engine_fixed_lines(app_src))
    for p in cfg["pages"]:
        L.add(p["speak"])
    for k, s in cfg["symbols"].items():
        L.add(s["say"]); L.add(s["ch"])
        for e in s["examples"]:
            L.add(e["say"])
        L.add("來看 " + s["ch"] + " 的筆順。" + ("" if s["n"] == 1 else "第 1 筆：") + s["tips"][0])
        L.add("寫好了，阿豆真棒！" + s["ch"] + "是 " + str(s["n"]) + " 畫。")
    for r in cfg["listen"]:
        L.add(r["say"])
    for q in cfg["quiz"]:
        L.add(q["say"]); L.add(RETRY + q["say"])
    for p in cfg.get("partners", []):
        L |= {p["appear"], p["joined"], p["help"], p["cry"]}
    return sorted(L)


def line_id(text):
    if len(text) == 1 and 0x3105 <= ord(text) <= 0x3129:
        return "iso_" + format(ord(text), "x")
    return "l_" + hashlib.md5(text.encode("utf-8")).hexdigest()[:10]


async def gen_audio(lines, outdir):
    import edge_tts
    outdir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(6)

    async def one(text):
        f = outdir / (line_id(text) + ".mp3")
        if f.exists() and f.stat().st_size > 2000:
            return
        async with sem:
            for attempt in range(4):
                try:
                    await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH).save(str(f))
                    if f.stat().st_size > 1000:
                        return
                except Exception as e:  # noqa: BLE001
                    print("retry", text, e)
                await asyncio.sleep(1.5 * (attempt + 1))
            raise RuntimeError("TTS failed: " + text)
    await asyncio.gather(*(one(t) for t in lines))


def patch_app(app, cfg):
    start = app.index("  const PAGES = [")
    end = app.index("  const NEXT_KEYS = [")
    end = app.index("\n", end) + 1
    pre = """  const L = window.LESSON;
  const PAGES = L.pages;
  const SYMBOLS = L.symbols;
  const LISTEN_ROUNDS = L.listen;
  const QUIZ_BANK = L.quiz;
  const NEXT_KEYS = L.next || [];
  const KEYS = L.keys;
  function quizChoices(q) {
    if (KEYS.length <= 3) return shuffle(KEYS);
    const others = KEYS.filter(function (k) { return k !== q.ans; });
    const pair = L.pairs[q.ans];
    let picks = [q.ans];
    if (pair && KEYS.indexOf(pair) >= 0) picks.push(pair);
    shuffle(others).forEach(function (k) { if (picks.length < 3 && picks.indexOf(k) < 0) picks.push(k); });
    return shuffle(picks);
  }
"""
    app = app[:start] + pre + app[end:]
    reps = [
        ("/* 阿豆的注音課 第 1 課 */", "/* 阿豆的注音課 第 %d 課 (built by lessons-src/build.py) */" % cfg["n"]),
        ('const keys = shuffle(["bo", "po", "mo"]);', "const keys = quizChoices(q);"),
        ('["bo", "po", "mo"]', "KEYS"),
        ("let listenAwarded = [false, false, false];", "let listenAwarded = LISTEN_ROUNDS.map(function () { return false; });"),
        ('renderPills($("#listenPills"), 3,', 'renderPills($("#listenPills"), LISTEN_ROUNDS.length,'),
        ("listenRound >= 3", "listenRound >= LISTEN_ROUNDS.length"),
        ('let strokeKey = "bo";', "let strokeKey = KEYS[0];"),
        ("let tracedDone = { bo: false, po: false, mo: false };", "let tracedDone = {};"),
        ('"第 " + (quizI + 1) + " 題／6 題"', '"第 " + (quizI + 1) + " 題／" + quiz.length + " 題"'),
        ('"6 題都完成了！可以按下一步看筆順。"', 'quiz.length + " 題都完成了！可以按下一步看筆順。"'),
        ('speak("來看 " + S.ch + " 的筆順。" + S.tips[0]);', 'speak("來看 " + S.ch + " 的筆順。" + (S.n === 1 ? "" : "第 1 筆：") + S.tips[0]);'),
        ('setMakimaGlyph("makimaAll", S2.ch, S2.color);',
         'const scr = container.closest(".screen"); const hold = scr && scr.querySelector(".makima-holder"); if (hold) setMakimaGlyph(hold, S2.ch, S2.color);'),
        ('"<img src=\\"images/makima.webp\\" alt=\\"瑪奇瑪老師\\" width=\\"287\\" height=\\"512\\">"',
         '"<img src=\\"../images/" + L.teacher.img + "\\" alt=\\"" + L.teacher.name + "\\" width=\\"" + L.teacher.w + "\\" height=\\"" + L.teacher.h + "\\">"'),
        ('    buildLearnScreen("bo");\n    buildLearnScreen("po");\n    buildLearnScreen("mo");\n',
         '    L.learnKeys.forEach(buildLearnScreen);\n    L.groups.forEach(function (g, gi) { buildSymGrid($("#grp" + gi), g, false); });\n'),
        ("    const src = AUDIO_MAP[text];", '    const src = AUDIO_MAP[text];\n    if (!src) console.warn("NO_AUDIO", text);'),
    ]
    q_old = """      const by = { bo: [], po: [], mo: [] };
      QUIZ_BANK.forEach(function (q) { by[q.ans].push(q); });
      quiz = shuffle(shuffle(by.bo).slice(0, 2).concat(shuffle(by.po).slice(0, 2), shuffle(by.mo).slice(0, 2)));"""
    q_new = """      const by = {};
      KEYS.forEach(function (k) { by[k] = []; });
      QUIZ_BANK.forEach(function (q) { by[q.ans].push(q); });
      let qs = [];
      KEYS.forEach(function (k) { qs = qs.concat(shuffle(by[k]).slice(0, L.quizPer)); });
      quiz = shuffle(qs);"""
    assert q_old in app, "quiz block"
    app = app.replace(q_old, q_new)
    for a, b in reps:
        assert a in app, "missing in app.js: " + a[:60]
        app = app.replace(a, b)
    PT = bool(cfg.get("partners"))
    if PT:
        app = app.replace("跟阿豆和波奇塔一起跳", "跟阿豆一起跳").replace("阿豆、波奇塔", "阿豆")
        hooks = [
            ("          setTimeout(function () {\n            if (quizI < quiz.length - 1) {",
             "          setTimeout(function () { quizAfterCorrect(q, function () {\n            if (quizI < quiz.length - 1) {"),
            ('              speak("都完成了，阿豆好棒！可以看筆順了。");\n            }\n          }, 500);',
             '              speak("都完成了，阿豆好棒！可以看筆順了。");\n            }\n          }); }, 500);'),
            ("        speak(S2.say);\n        const scr",
             "        markTap(container, b.getAttribute(\"data-k\"));\n        speak(S2.say, { onend: function () { onGroupTap(container); } });\n        const scr"),
            ("    startConfetti();\n    setAdouPose($(\"#adouEnd\"), \"jump\");",
             "    endPartners();\n    startConfetti();\n    setAdouPose($(\"#adouEnd\"), \"jump\");"),
            ("    L.learnKeys.forEach(buildLearnScreen);", "    buildBar();\n    L.learnKeys.forEach(buildLearnScreen);"),
            ("  /* ---------- init ---------- */", PJ.JS + "\n  /* ---------- init ---------- */"),
        ]
        for a, b in hooks:
            assert a in app, "partner hook missing: " + a[:60]
            app = app.replace(a, b, 1)
    app = _swap_cast_names(app, cfg)
    # welcome minis: tap to hear the isolated sound (the symbol itself)
    app = app.replace('    L.learnKeys.forEach(buildLearnScreen);',
                      '    $$("#welcomeGlyphs .mini").forEach(function (m, i) { m.style.cursor = "pointer"; m.addEventListener("click", function () { unlockAudio(); speak(SYMBOLS[KEYS[i]].ch); }); });\n    L.learnKeys.forEach(buildLearnScreen);', 1)
    return app


def img_tag(who, cfg):
    t = cfg[who]
    return f'<img src="../images/{t["img"]}" alt="{t["name"]}" width="{t["w"]}" height="{t["h"]}">'


def patch_body(body, cfg):
    n = cfg["n"]; C = LESSONS[n]; keys = cfg["keys"]; tname = cfg["teacher"]["name"]
    chs = "、".join(SYM[k]["ch"] for k in keys)
    if C.get("groups"):
        learn = []
        for i, g in enumerate(C["groups"]):
            learn.append(f'    <section class="screen" id="sc-learn-g{i}" data-title="{C["group_title"][i]}">\n'
                         f'      <h2>{C["group_title"][i]}</h2>\n'
                         f'      <p class="lead">' + ("點一點每個符號，聽一聽。三個都點過，夥伴就會出來幫忙！" if cfg.get("partners") else f"點一點符號，{tname}會把它舉起來，再一起念一次。") + '</p>\n'
                         f'      <div class="makima-holder" id="makimaG{i}">{img_tag("teacher", cfg)}<span class="makima-card-glyph"></span></div>\n'
                         f'      <div class="sym-grid" id="grp{i}"></div>\n    </section>')
        learn_html = "\n".join(learn)
    else:
        learn_html = "\n".join(f'    <section class="screen" id="sc-learn-{k}" data-title="認識{SYM[k]["ch"]}"></section>' for k in keys)
    old_learn = re.search(r'    <section class="screen" id="sc-learn-bo".*?</section>\n.*?id="sc-learn-po".*?</section>\n.*?id="sc-learn-mo".*?</section>', body, re.S)
    assert old_learn
    body = body[:old_learn.start()] + learn_html + body[old_learn.end():]
    nq = len(keys) * C["quiz_per"]
    PT = bool(cfg.get("partners"))
    if PT:
        body = partner_body(body, cfg)
    reps = [
        ('<small>第 1 課　ㄅ　ㄆ　ㄇ</small>', f'<small>第 {n} 課　{C["title"]}</small>'),
        ('<div class="hud">', '<div class="hud">\n      <a class="home-link" href="../" title="回到選課">🏠 選課</a>'),
        ('<span class="makima-card-glyph" style="color:#E85D4C">ㄅ</span>',
         f'<span class="makima-card-glyph" style="color:{SYM[keys[0]]["color"]}">{SYM[keys[0]]["ch"]}</span>'),
        ("今天是第 1 課，我們要認識三個注音好朋友：",
         f"今天是第 {n} 課，" + ("複習九個注音好朋友：" if n == 4 else "我們要認識三個注音好朋友：")),
        ("阿豆，三個符號都在這裡。點點看，瑪奇瑪老師會把符號舉起來。",
         ("阿豆，九個符號都在這裡。" if n == 4 else "阿豆，三個符號都在這裡。") + f"點點看，{tname}會把符號舉起來。"),
        ("共 6 題。", f"共 {nq} 題。"),
        ("第 1 題／6 題", f"第 1 題／{nq} 題"),
        ("我們今天認識了 ㄅ、ㄆ、ㄇ。", ("我們今天複習了 " if n == 4 else "我們今天認識了 ") + chs + "。"),
        ("下一課預告：ㄈ　ㄉ　ㄊ", C["next_text"]),
        ('<a class="hw-link" href="lesson01_作業.pdf" download>下載第 1 課作業單（PDF）</a>',
         f'<a class="hw-link" href="../lesson{n:02d}_作業.pdf" download>下載第 {n} 課作業單（PDF）</a>\n'
         f'        <div><a class="plan-link" href="../lesson{n:02d}_教案.pdf" target="_blank" rel="noopener">給爸爸：第 {n} 課教案（PDF）</a></div>'),
        ("再上一次第 1 課", f"再上一次第 {n} 課"),
        ('<div class="pochita-bubble">嚕嚕嚕！</div>', f'<div class="pochita-bubble">{cfg["buddy"]["cheer"]}</div>'),
        ('<img src="images/makima.webp" alt="瑪奇瑪老師" width="287" height="512">', img_tag("teacher", cfg)),
        ('<img src="images/pochita.webp" alt="波奇塔" width="444" height="512">', img_tag("buddy", cfg)),
        ('src="images/', 'src="../images/'),
    ]
    for a, b in reps:
        if PT and a in ('<div class="pochita-bubble">嚕嚕嚕！</div>', '<img src="images/pochita.webp" alt="波奇塔" width="444" height="512">'):
            continue
        assert a in body, "missing in body.html: " + a[:60]
        body = body.replace(a, b)
    body = _swap_cast_names(body, cfg)
    # worksheet link on the welcome screen too
    body = body.replace('<p class="dad-note">給爸爸：這一課',
                        f'<p class="dad-note"><a href="../lesson{n:02d}_作業.pdf" download>📄 第 {n} 課作業單</a>　<a href="../lesson{n:02d}_教案.pdf" target="_blank" rel="noopener">📘 教案</a></p>\n        <p class="dad-note">給爸爸：這一課', 1)
    return body


def partner_imgs(cfg, cls="", silhouette=False):
    return "".join(f'<img src="../images/{p["img"]}" alt="{p["name"]}" data-k="{p["key"]}" class="{cls}{" sil" if silhouette else ""}" '
                   f'width="{p["w"]}" height="{p["h"]}">' for p in cfg["partners"])


def partner_body(body, cfg):
    """Swap the Chainsaw-Man cast of the lesson-1 body for the adventurer-阿豆 / partner cast."""
    av, cap, mode = cfg["avatar"], cfg["capsule"], cfg["mode"]
    avatar_img = f'<img src="../images/{av["img"]}" alt="阿豆" width="{av["w"]}" height="{av["h"]}">'
    def sub(pat, repl, flags=re.S):
        nonlocal body
        new, k = re.subn(pat, lambda m: repl, body, count=1, flags=flags)
        assert k == 1, "partner_body: no match " + pat[:50]
        body = new
    # welcome: trainer-with-card + (silhouette) partners
    a = body.index('<div class="welcome-cast">'); b = body.index('<h2>嗨，阿豆！準備好了嗎？</h2>')
    body = body[:a] + ('<div class="welcome-cast">\n'
        '          <div class="makima-holder makima-sm" id="makimaWelcome">\n'
        '            <img src="images/makima.webp" alt="瑪奇瑪老師" width="287" height="512">\n'
        '            <span class="makima-card-glyph" style="color:#E85D4C">ㄅ</span>\n'
        '          </div>\n'
        f'          <div class="cre-row bobbing" id="partnersWelcome">{partner_imgs(cfg, silhouette=True)}</div>\n'
        '        </div>\n        ') + body[b:]
    # listen: only the trainer holding the card (no second 阿豆)
    sub(r'\s*<div class="adou-wrap">\s*<div class="adou adou-pic idle" id="adouListen">.*?</div>\s*</div>', "")
    # break: 阿豆 + capsule (lesson 3) or the three partners (lesson 4)
    brk = (f'<img class="capsule-pic" src="../images/{cap["img"]}" alt="收服膠囊" width="{cap["w"]}" height="{cap["h"]}">'
           if mode == "capture" else partner_imgs(cfg))
    sub(r'<div class="mascot-pic idle" id="pochitaBreak">.*?</div>', f'<div class="cre-row bobbing" id="partnersBreak">{brk}</div>')
    # end
    sub(r'<div class="mascot-pic idle jump" id="pochitaEnd">\s*<img[^>]*>\s*<div class="pochita-bubble">[^<]*</div>\s*</div>',
        f'<div class="cre-row bobbing" id="partnersEnd">{partner_imgs(cfg, silhouette=True)}</div>')
    body = body.replace('<div class="star-total" id="endStars">今天得到 0 顆星星</div>',
                        '<div class="star-total" id="endStars">今天得到 0 顆星星</div>\n        <p class="lead" id="endCount"></p>', 1)
    body = body.replace('id="pochitaEnd"', 'id="partnersEnd"')
    # quiz pop-up mascot -> capture overlay
    sub(r'<div class="pochita-pop hidden" id="pochitaPop"[^>]*>\s*<img[^>]*>\s*<div class="pochita-bubble">[^<]*</div>\s*</div>\n',
        PJ.OVERLAY_HTML.replace("{CAPS}", cap["img"]))
    # adou slots (wood / break / end) use the no-card wave pose
    body = body.replace('<img src="images/adou.webp" alt="阿豆" width="221" height="512">', avatar_img)
    # partner bar under the header
    body = body.replace("  <main>\n", PJ.BAR_HTML + "  <main>\n", 1)
    lead = ("答對注音，就能收服夥伴！" if mode == "capture" else "每複習完一關，夥伴就會出來幫忙！")
    for a_, b_ in [("瑪奇瑪老師會出示注音，答對了波奇塔會來慶祝。<br>", lead + "<br>"),
                   ("瑪奇瑪老師會出示注音。先把話聽完", "冒險卡會亮出注音。先把話聽完"),
                   ("跟著阿豆和波奇塔：", "跟著阿豆：")]:
        assert a_ in body, "partner_body text: " + a_
        body = body.replace(a_, b_)
    return body


def extra_css(cfg):
    base = _base_css(cfg)
    if not cfg.get("partners"):
        return base
    c = cfg["teacher"]["card"]
    return base + PJ.CSS.replace("{AW}", str(cfg["avatar"]["w"])).replace("{AH}", str(cfg["avatar"]["h"])) + (
        f".makima-card-glyph {{ transform: rotate({c.get('rotate', '0deg')}); font-size: 12cqh; }}\n")


def _base_css(cfg):
    t, b = cfg["teacher"], cfg["buddy"]; c = t["card"]
    return f"""
/* ===== lesson 2-4 overrides: original mascots ===== */
.makima-holder {{ aspect-ratio: {t['w']} / {t['h']}; }}
.makima-card-glyph {{ left: {c['left']}; top: {c['top']}; width: {c['width']}; height: {c['height']}; }}
.pochita-pop, .mascot-pic {{ aspect-ratio: {b['w']} / {b['h']}; }}
.home-link {{ display:inline-flex; align-items:center; gap:4px; padding:6px 12px; border-radius:999px; background:#fff;
  color:var(--ink); font-weight:800; text-decoration:none; border:2px solid #E6DCCE; white-space:nowrap; }}
.home-link:hover {{ background:#FFF4E0; }}
.plan-link {{ font-size: 15px; color: var(--ink); }}
[id^="sc-learn-g"] .makima-holder {{ margin: 4px auto 10px; }}
"""


def _subset_woff(font_path, text, font_number=None):
    with tempfile.TemporaryDirectory() as td:
        tf = Path(td) / "t.txt"; tf.write_text(text, encoding="utf-8")
        out = Path(td) / "f.woff"
        cmd = ["pyftsubset", str(font_path), f"--text-file={tf}", "--flavor=woff", f"--output-file={out}",
               "--layout-features=*", "--no-hinting"]
        if font_number is not None:
            cmd.append(f"--font-number={font_number}")
        subprocess.run(cmd, check=True)
        return base64.b64encode(out.read_bytes()).decode()


def font_css(text):
    """Embed Noto Sans CJK TC Regular (400) and Bold (700), matching lesson 1."""
    faces = []
    for path, weight in ((NOTO_REG, 400), (NOTO_BOLD, 700)):
        b64 = _subset_woff(path, text, NOTO_TC_INDEX)
        faces.append(
            '@font-face {\n  font-family: "LessonTC";\n  src: url("data:font/woff;base64,'
            + b64 + '") format("woff");\n  font-weight: ' + str(weight)
            + ';\n  font-style: normal;\n  font-display: swap;\n}\n'
        )
    return "".join(faces)


HEAD = """<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#1F5A64">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <title>阿豆的注音課・第 %d 課 %s</title>
  <style>
"""


def build(n):
    cfg = build_config(n)
    app_src = (ENG / "app.js").read_text(encoding="utf-8")
    app = patch_app(app_src, cfg)
    body = patch_body((ENG / "body.html").read_text(encoding="utf-8"), cfg)
    css = (ENG / "style.css").read_text(encoding="utf-8") + extra_css(cfg)
    lines = all_lines(cfg, app)
    out = REPO / f"lesson{n:02d}"; adir = out / "audio"
    asyncio.run(gen_audio(lines, adir))
    amap = {t: f"audio/{line_id(t)}.mp3" for t in lines}
    (adir / "manifest.json").write_text(json.dumps({"voice": VOICE, "rate": RATE, "pitch": PITCH,
        "lines": {line_id(t): t for t in lines}}, ensure_ascii=False, indent=1), encoding="utf-8")
    if cfg.get("partners"):  # drop mp3s of the previous (old-theme) lines
        keep = {line_id(t) + ".mp3" for t in lines}
        for f in adir.glob("*.mp3"):
            if f.name not in keep:
                f.unlink()
    mapjs = "window.ZHUYIN_AUDIO_MAP = " + json.dumps(amap, ensure_ascii=False) + ";\n"
    (adir / "map.js").write_text(mapjs, encoding="utf-8")
    need = list(dict.fromkeys(list(cfg["keys"]) + list(cfg["next"])))
    zh = {"vb": STROKES["vb"], "glyphs": {k: {"ch": STROKES["glyphs"][k]["ch"], "d": STROKES["glyphs"][k]["d"]} for k in need},
          "strokes": {s: STROKES["strokes"][s] for k in cfg["keys"] for s in STROKES["glyphs"][k]["strokes"]}}
    data_js = "const ZH = " + json.dumps(zh, ensure_ascii=False) + ";\nwindow.LESSON = " + json.dumps(cfg, ensure_ascii=False) + ";\n"
    alltext = body + app + data_js + css + "".join(lines) + "０１２３４５６７８９0123456789：／，。！？「」（）～"
    chars = "".join(sorted(set(alltext)))
    title = LESSONS[n]["title"].replace("　", "")
    html_out = (HEAD % (n, title) + font_css(chars) + css + "\n  </style>\n</head>\n<body>\n" + body +
                "\n<script>\n" + data_js + mapjs + app + "</script>\n</body>\n</html>\n")
    (out / "index.html").write_text(html_out, encoding="utf-8")
    print(f"lesson{n:02d}: {len(lines)} lines, index.html {len(html_out)//1024} KB")


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or sorted(LESSONS)
    for n in ns:
        build(n)
