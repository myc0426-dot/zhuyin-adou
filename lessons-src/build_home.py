#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write the kid-friendly lesson picker at repo-root index.html."""
import sys
from pathlib import Path
SRC = Path(__file__).resolve().parent; REPO = SRC.parent
sys.path.insert(0, str(SRC))
from build import font_css  # noqa: E402

CARDS = [
    (1, "ㄅ ㄆ ㄇ", "第一次見面", "#E85D4C", "#FDE9E5", ["adou.webp"]),
    (2, "ㄈ ㄉ ㄊ", "瑪奇瑪和波奇塔又來了", "#E0742C", "#FFF0DF", ["makima.webp", "adou.webp", "pochita.webp"]),
    (3, "ㄋ ㄌ ㄍ", "收服三位夥伴", "#D9488B", "#FCE6F0", ["trainer_card.webp", "p_dian.webp", "p_jiu.webp"]),
    (4, "複習 ㄅ～ㄍ", "夥伴來幫忙・複習大冒險", "#3B6FD9", "#E4ECFC", ["trainer_wave.webp", "p_ye.webp", "p_dian.webp"]),
]


def card(n, syms, sub, color, bg, imgs):
    pics = "".join(f'<img src="images/{i}" alt="" loading="lazy">' for i in imgs)
    return f'''
  <div class="card" style="--c:{color};--bg:{bg}">
    <a class="go" href="lesson{n:02d}/" aria-label="第 {n} 課 {syms}">
      <div class="num">第 {n} 課</div>
      <div class="cast">{pics}</div>
      <div class="syms">{syms}</div>
      <div class="sub">{sub}</div>
      <div class="play">▶ 開始上課</div>
    </a>
    <div class="dad"><a href="lesson{n:02d}_作業.pdf" download>📄 作業單</a><a href="lesson{n:02d}_教案.pdf" target="_blank" rel="noopener">📘 教案</a></div>
  </div>'''


def main():
    cards = "".join(card(*c) for c in CARDS)
    body = f'''<header>
  <img class="hero" src="images/adou.webp" alt="阿豆">
  <div><h1>阿豆的注音課</h1><p>阿豆，今天要上哪一課呢？點一下卡片就開始！</p></div>
</header>
<main class="grid">{cards}
</main>
<footer>給爸爸：每課約 20 分鐘，作業單請用 A4 列印。聲音：HsiaoChen（台灣中文）。筆順依據教育部《國語注音符號手冊》。</footer>'''
    css = """
:root{--ink:#24343C}
*{box-sizing:border-box}
body{margin:0;font-family:"LessonTC","Noto Sans CJK TC","PingFang TC","Microsoft JhengHei",sans-serif;color:var(--ink);
  background:radial-gradient(circle at 20% 10%,#FFF6E3 0,#FFF6E3 30%,transparent 31%),linear-gradient(160deg,#FFF9EF,#F3F7FF);min-height:100vh}
header{display:flex;align-items:center;gap:18px;max-width:1100px;margin:0 auto;padding:22px 20px 6px}
header .hero{height:120px;width:auto;filter:drop-shadow(0 4px 8px rgba(36,52,60,.2));animation:bob 2.4s ease-in-out infinite}
h1{margin:0;font-size:44px;letter-spacing:2px}
header p{margin:6px 0 0;font-size:22px}
.grid{max-width:1100px;margin:0 auto;padding:16px 20px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.card{background:var(--bg);border:4px solid var(--c);border-radius:28px;box-shadow:0 8px 0 var(--c);display:flex;flex-direction:column;overflow:hidden;transition:transform .15s}
.card:hover{transform:translateY(-4px) rotate(-.5deg)}
.go{display:flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--ink);padding:16px 12px 10px;flex:1}
.num{background:var(--c);color:#fff;font-weight:800;font-size:22px;padding:4px 18px;border-radius:999px}
.cast{height:150px;display:flex;align-items:flex-end;justify-content:center;gap:2px;margin:10px 0 4px}
.cast img{height:100%;width:auto;filter:drop-shadow(0 3px 5px rgba(36,52,60,.18))}
.cast img:nth-child(2){height:88%}
.cast img:nth-child(3){height:62%}
.syms{font-size:46px;font-weight:700;color:var(--c);letter-spacing:4px;line-height:1.1}
.sub{font-size:20px;margin-top:4px}
.play{margin-top:12px;background:var(--c);color:#fff;font-size:24px;font-weight:800;padding:10px 26px;border-radius:999px;box-shadow:0 4px 0 rgba(0,0,0,.18)}
.dad{display:flex;justify-content:center;gap:16px;padding:10px;border-top:2px dashed var(--c);font-size:16px}
.dad a{color:var(--ink);text-decoration:none;font-weight:700}
footer{max-width:1100px;margin:0 auto;padding:6px 20px 28px;font-size:15px;opacity:.8}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@media (max-width:640px){h1{font-size:32px}header p{font-size:18px}header .hero{height:90px}}
"""
    page = ('<!DOCTYPE html>\n<html lang="zh-Hant-TW">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<title>阿豆的注音課・選課</title>\n<style>\n'
            + font_css("".join(sorted(set(body + "選課")))) + css + "</style>\n</head>\n<body>\n" + body + "\n</body>\n</html>\n")
    (REPO / "index.html").write_text(page, encoding="utf-8")
    print("index.html", len(page) // 1024, "KB")


if __name__ == "__main__":
    main()
