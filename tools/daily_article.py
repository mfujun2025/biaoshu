"""标书.com 每日长尾词文章发布辅助脚本。

用法：
  python tools/daily_article.py next          # 输出今日应选的长尾词（JSON），供 AI 据此写作
  python tools/daily_article.py commit <slug> <标题> <长尾词id>  # 写完文章后：同步索引+去重记录

设计说明：文章正文由 AI 每天现场撰写（4000-5000 字），本脚本负责确定性的选词、
索引同步与去重登记，避免 AI 手改多个文件出错。
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KEYWORDS = REPO / "data" / "longtail-keywords.json"
PUBLISHED = REPO / "data" / "published-keywords.json"
ARTICLES_INDEX = REPO / "articles" / "index.html"
ARTICLES_JSON = REPO / "data" / "articles.json"
SITEMAP = REPO / "sitemap.xml"
DOMAIN = "https://xn--1jqr83d.com"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_next():
    kw_data = load_json(KEYWORDS)
    pub = load_json(PUBLISHED)
    used_ids = {r["id"] for r in pub.get("used", [])}
    cat_pri = kw_data["category_priority"]
    comp_pri = kw_data["competition_priority"]

    def rank(item):
        return (cat_pri.get(item["cat"], 99), comp_pri.get(item["comp"], 99), item["id"])

    candidates = [k for k in kw_data["keywords"] if k["id"] not in used_ids]
    candidates.sort(key=rank)
    if not candidates:
        print(json.dumps({"error": "词池已全部用完，请重置 published-keywords.json 的 used 数组"}, ensure_ascii=False))
        return
    print(json.dumps({
        "selected": candidates[0],
        "remaining": len(candidates),
        "total": kw_data["total"],
        "date": date.today().isoformat(),
    }, ensure_ascii=False, indent=2))


def slugify(text, slug_arg):
    """用传入的 slug；若空则从长尾词生成拼音式占位（要求 AI 显式传入）。"""
    if slug_arg:
        return re.sub(r"[^a-z0-9-]", "", slug_arg.lower())
    raise SystemExit("必须提供 slug 参数")


def cmd_commit(slug, title, kw_id):
    kw_data = load_json(KEYWORDS)
    pub = load_json(PUBLISHED)
    kw = next((k for k in kw_data["keywords"] if k["id"] == int(kw_id)), None)
    if not kw:
        raise SystemExit(f"未找到长尾词 id={kw_id}")
    article_path = REPO / "articles" / f"{slug}.html"
    if not article_path.exists():
        raise SystemExit(f"文章文件不存在：{article_path}")
    url = f"{DOMAIN}/articles/{slug}.html"
    today = date.today().isoformat()
    desc = f"围绕“{kw['kw']}”的实用解读，讲清概念、常见误区与可操作方法，帮助读者快速判断和落地。"

    # 1) articles/index.html：在 .article-grid 顶部插入卡片
    idx = ARTICLES_INDEX.read_text(encoding="utf-8")
    m = re.search(r'(<div class="article-grid">\s*)', idx)
    if not m:
        raise SystemExit("articles/index.html 未找到 article-grid")
    card = (
        f'      <article class="article-card" data-article-card data-tags="{kw["cat"]} {kw["kw"]}">\n'
        f'        <div class="thumb">{slug[:2].upper()}</div>\n'
        f'        <div class="body"><div class="meta">{today} · {kw["cat"].split(" ", 1)[-1]}</div>\n'
        f'          <h3><a href="{slug}.html">{title}</a></h3>\n'
        f'          <p>{desc}</p>\n'
        f'          <a class="more" href="{slug}.html">阅读全文 →</a>\n'
        f'        </div>\n'
        f'      </article>\n'
    )
    idx = idx[:m.end(1)] + card + idx[m.end(1):]
    # 文章计数 +1
    idx = re.sub(
        r"共 \d+ 篇文章 · 按发布时间排序",
        "共 {n} 篇文章 · 按发布时间排序".format(n=len(list((REPO / 'articles').glob('*.html'))) - 1),
        idx, count=1,
    )
    ARTICLES_INDEX.write_text(idx, encoding="utf-8")

    # 2) data/articles.json：数组开头追加
    arts = load_json(ARTICLES_JSON)
    arts.insert(0, {
        "title": title,
        "url": f"/articles/{slug}.html",
        "slug": slug,
        "description": desc,
        "date": today,
        "keyword": kw["kw"],
        "category": kw["cat"],
    })
    ARTICLES_JSON.write_text(json.dumps(arts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 3) sitemap.xml：在 articles/ 条目后插入
    sm = SITEMAP.read_text(encoding="utf-8")
    anchor = f'  <url><loc>{DOMAIN}/articles/</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>\n'
    if anchor in sm and f"/articles/{slug}.html" not in sm:
        entry = f'  <url><loc>{url}</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>\n'
        sm = sm.replace(anchor, anchor + entry, 1)
        SITEMAP.write_text(sm, encoding="utf-8")

    # 4) 去重记录
    pub.setdefault("used", []).append({
        "id": kw["id"], "kw": kw["kw"], "slug": slug, "date": today,
    })
    PUBLISHED.write_text(json.dumps(pub, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "slug": slug, "title": title, "url": url, "keyword": kw["kw"],
        "article": str(article_path),
        "synced": ["articles/index.html", "data/articles.json", "sitemap.xml", "data/published-keywords.json"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    action = sys.argv[1]
    if action == "next":
        cmd_next()
    elif action == "commit" and len(sys.argv) >= 5:
        cmd_commit(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit(__doc__)
