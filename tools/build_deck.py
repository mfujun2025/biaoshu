#!/usr/bin/env python3
"""从 data/slides.json 重建首页的 PPT 演示区与逐页文字版。

用法：python tools/build_deck.py
输入：tools/index.base.html（无演示区的首页底稿）、data/slides.json、assets/slides/*.webp
输出：index.html（可重复执行，始终从底稿重新生成）
"""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'tools' / 'index.base.html'
DATA = ROOT / 'data' / 'slides.json'
OUT = ROOT / 'index.html'


def esc(value):
    return html.escape(str(value), quote=True)


def pad(n):
    return f'{n:02d}'


def build_slides(slides):
    parts = []
    for i, s in enumerate(slides):
        n = s['page']
        title = s['title']
        texts = s['texts']
        candidates = [t for t in texts[:5] if len(t) >= 8 and not t.strip().isdigit()]
        short = max(candidates, key=len) if candidates else (texts[0] if texts else '')
        loading = 'eager' if i < 2 else 'lazy'
        active = i == 0
        full = '<h3>' + esc(title) + '</h3>' + ''.join(f'<p>{esc(t)}</p>' for t in texts)
        parts.append(
            f'''      <section class="deck-slide{' is-active' if active else ''}" data-index="{i}" data-title="{esc(title)}" aria-label="第 {n} 页：{esc(title)}" aria-hidden="{'false' if active else 'true'}">
        <img src="{esc(s['image'])}" alt="PPT 第 {n} 页：{esc(title)}" loading="{loading}" decoding="async" width="1600" height="900">
        <div class="deck-caption">
          <span class="deck-num">{pad(n)} / {len(slides)}</span>
          <h2>{esc(title)}</h2>
          <span class="deck-short">{esc(short)}</span>
        </div>
        <div class="slide-fulltext" data-fulltext hidden>{full}</div>
      </section>'''
        )
    return '\n'.join(parts)


def build_overview(slides):
    parts = []
    for i, s in enumerate(slides):
        active = i == 0
        parts.append(
            f'''          <button class="overview-item{' is-active' if active else ''}" type="button" data-index="{i}" aria-current="{'true' if active else 'false'}">
            <img src="{esc(s['thumb'])}" alt="" loading="lazy" width="360" height="203">
            <b>{pad(s['page'])} · {esc(s['title'])}</b>
          </button>'''
        )
    return '\n'.join(parts)


def build_transcript(slides):
    parts = []
    for s in slides:
        body = ''.join(f'<p>{esc(t)}</p>' for t in s['texts'])
        parts.append(
            f'''      <details class="transcript-item" id="slide-text-{s['page']}">
        <summary><span class="t-num">{pad(s['page'])}</span><span>{esc(s['title'])}</span></summary>
        <div class="t-body">{body}</div>
      </details>'''
        )
    return '\n'.join(parts)


def main():
    base = BASE.read_text(encoding='utf-8')
    data = json.loads(DATA.read_text(encoding='utf-8'))
    slides = data['slides']
    total = len(slides)

    deck_block = f'''<!-- DECK:START -->
<section class="deck" id="deck" aria-label="链企AI 产品介绍 PPT 演示">
  <h1 class="deck-sr-only">标书.com · 链企AI 产品介绍演示</h1>
  <div class="deck-stage">
{build_slides(slides)}
  </div>
  <div class="deck-progress"><span data-deck-progress></span></div>
  <div class="deck-controls">
    <button class="deck-btn arrow" type="button" data-deck-prev aria-label="上一页">←</button>
    <span class="deck-counter" data-deck-counter aria-live="polite">01 / {total}</span>
    <button class="deck-btn arrow" type="button" data-deck-next aria-label="下一页">→</button>
    <button class="deck-btn" type="button" data-deck-overview>目录</button>
    <button class="deck-btn" type="button" data-deck-text>文字版</button>
  </div>
  <a class="deck-scroll" href="#reading">阅读文字版介绍 ↓</a>
  <div class="deck-overlay" role="dialog" aria-modal="true" aria-label="演示辅助面板" aria-hidden="true">
    <div class="overlay-inner">
      <div class="overlay-head">
        <h2 data-overlay-title>全部页面</h2>
        <button class="deck-btn deck-close" type="button" aria-label="关闭面板">关闭 ✕</button>
      </div>
      <div data-panel="overview">
        <div class="overview-grid">
{build_overview(slides)}
        </div>
      </div>
      <div class="text-view" data-panel="text" hidden><div data-overlay-body></div></div>
    </div>
  </div>
</section>
<section class="section container deck-transcript" id="deck-transcript">
  <div class="section-head transcript-lead">
    <span class="eyebrow">PRESENTATION TRANSCRIPT · 演示文字版</span>
    <h2>PPT 全文逐页文字版</h2>
    <p class="lead">以下是首页演示文稿的逐页文字内容，便于检索、复制与无障碍阅读。</p>
  </div>
{build_transcript(slides)}
</section>
<!-- DECK:END -->
<!-- READING:START -->
<div id="reading">'''

    replacement = '<main id="main">\n' + deck_block + '\n'
    assert '<main id="main">' in base, '底稿缺少 main 标记'
    base = base.replace('<main id="main">', replacement, 1)
    assert '</main>' in base, '底稿缺少 /main 标记'
    base = base.replace('</main>', '</div>\n<!-- READING:END -->\n</main>', 1)

    css_anchor = '<link rel="stylesheet" href="assets/css/style.css">'
    assert css_anchor in base, '底稿缺少样式表链接'
    head_extra = css_anchor + '''
  <link rel="stylesheet" href="assets/css/deck.css">
  <link rel="preload" as="image" href="assets/slides/slide-01.webp">
  <meta property="og:image" content="https://xn--1jqr83d.com/assets/slides/slide-01.webp">'''
    base = base.replace(css_anchor, head_extra, 1)

    script_anchor = '<script src="assets/js/main.js"></script>'
    assert script_anchor in base, '底稿缺少脚本链接'
    base = base.replace(script_anchor, script_anchor + '\n<script src="assets/js/deck.js"></script>', 1)

    OUT.write_text(base, encoding='utf-8')
    print(f'built {OUT.relative_to(ROOT)} with {total} slides')


if __name__ == '__main__':
    main()
