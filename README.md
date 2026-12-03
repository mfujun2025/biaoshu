# 标书.com 资讯站

以中文域名「标书.com」（punycode：`xn--1jqr83d.com`）为品牌和访问地址的资讯型网站。内容基于《链企 AI公司及产品介绍 v6.pptx》整理，用于展示核心主题、产品服务、优势亮点、数据与案例，并支持持续更新文章资讯。

## 站点结构

| 文件 | 说明 |
| --- | --- |
| `index.html` | 首页：PPT 演示式首屏（35 页可翻页）+ 逐页文字版 + 原图文介绍（由 `tools/build_deck.py` 生成，勿直接编辑） |
| `services.html` | 产品服务：标讯智能体、系统架构、AI 写作、查重、商务标与资信库 |
| `advantages.html` | 核心优势、查重优势、竞品横评、四大壁垒、即将上线能力、FAQ |
| `enterprise.html` | 企业版六项能力 |
| `enterprise-intro.html` | 企业版方案与价格（单文件静态页，含 `#enterprise` 锚点；由 `tools/build_clone.py` 的复刻工程生成，勿手工大改） |
| `images/enterprise-intro/` | 企业版介绍页的 13 张样张；`images/logo-icon.png`、`qrcode.png`、`favicon.ico` 与 `fonts/*.woff2` 亦为该页资源 |
| `about.html` | 公司介绍与本站说明 |
| `articles/index.html` | 资讯列表（带关键词筛选） |
| `articles/*.html` | 文章页 |
| `assets/css/style.css` | 全站基础样式 |
| `assets/css/deck.css` | 首页 PPT 演示区样式（含移动端适配） |
| `assets/js/main.js` | 移动端菜单、导航高亮、资讯筛选、页脚年份 |
| `assets/js/deck.js` | 首页翻页、键盘/触摸导航、目录与文字版浮层 |
| `data/articles.json` | 文章元数据索引（便于外部系统读取） |
| `data/slides.json` | 35 页 PPT 的标题与逐页文字，驱动演示区与文字版 |
| `assets/slides/*.webp` | 35 页 PPT 渲染图（1600×900）及 `thumbs/` 缩略图 |
| `tools/index.base.html` | 首页底稿：演示区之外的图文内容，修改首页正文请改这里 |
| `tools/build_deck.py` | 从底稿 + slides.json 重建 `index.html` |
| `sitemap.xml` / `robots.txt` | 搜索引擎收录配置 |
| `CNAME` | GitHub Pages 自定义域名：`xn--1jqr83d.com` |

## 如何新增一篇文章

1. 复制 `articles/biaoshu-chachong.html` 为 `articles/your-slug.html`。
2. 修改 `<title>`、`meta description`、`og:*`、`canonical` 及 JSON-LD 中的标题、日期与 URL。
3. 替换文章正文；保留目录、内部链接、上/下一篇导航结构。
4. 在 `articles/index.html` 的 `.article-grid` 中新增一张 `<article class="article-card" data-article-card>` 卡片。
5. 在 `index.html` 的「最新文章」区块新增一张卡片（如只保留 3 篇，删除最旧的一张）。
6. 在 `data/articles.json` 数组开头追加一条元数据。
7. 在 `sitemap.xml` 增加一个 `<url>` 条目。

> 提示：文章卡片是静态 HTML，不是 JS 渲染——这样对搜索引擎更友好。筛选功能只作用于列表页。

## 如何更新首页 PPT 演示

首页的演示区、目录浮层与逐页文字版都由脚本生成，**不要直接编辑 `index.html`**。

1. 用 `slidep inspect` 重新提取新版 PPT 文字，用 `slidep screenshot` 逐页导出 PNG。
2. 将 PNG 转为 WebP（1600×900，质量 82），放到 `assets/slides/`；缩略图放到 `assets/slides/thumbs/`，命名保持 `slide-01.webp` … `slide-35.webp`。
3. 更新 `data/slides.json` 中每页的 `title`、`image`、`thumb` 与 `texts`。
4. 运行 `python tools/build_deck.py` 重新生成 `index.html`。
5. 如果要改演示区下方的图文介绍或「最新文章」卡片，先改 `tools/index.base.html` 再重新生成。

演示区支持：左右方向键 / 空格翻页、Home/End 跳首尾、触摸滑动、目录缩略图跳转、单页文字版浮层；页面下方另有可展开的完整逐页文字版，便于搜索引擎抓取与无障碍阅读。

## 如何修改导航或页脚

导航与页脚在每个页面顶部/底部各有一份。批量修改时逐个 HTML 文件同步即可；样式统一在 `assets/css/style.css`，不要写内联样式覆盖（少数深色区块例外）。

## 本地预览

```bash
cd biaoshu-site
python -m http.server 8000
# 浏览器打开 http://localhost:8000
```

## 部署

仓库：`https://github.com/mfujun2025/biaoshu`

本站为纯静态站点，无需构建步骤。将本目录内容提交到仓库根目录，在 GitHub 仓库设置中将 Pages 部署源设为 `main` 分支根目录，并确认自定义域名 `标书.com` 的 CNAME 解析已配置。

## SEO 约定

- 中文域名在代码中使用 punycode `xn--1jqr83d.com`，品牌展示使用「标书.com」。
- 每个页面有独立 title、description、canonical 与 Open Graph 标签。
- 首页含 Organization + WebSite 结构化数据；文章页含 Article + BreadcrumbList；优势页含 FAQPage；列表页含 CollectionPage。
- 新增页面时同步更新 `sitemap.xml`。

## 内容免责说明

网站数据、指标与演示场景来自产品介绍材料，内容仅供参考，不构成采购承诺或效果保证；具体产品能力以官方说明为准。
