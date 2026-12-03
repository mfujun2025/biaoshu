# 标书.com 资讯站

以中文域名「标书.com」（punycode：`xn--1jqr83d.com`）为品牌和访问地址的资讯型网站。内容聚焦 AI 标书写作与投标全流程，展示产品服务、企业版方案与价格、核心优势、数据与案例，并持续更新文章资讯。

## 站点结构

| 文件 | 说明 |
| --- | --- |
| `index.html` | 首页：企业版方案与价格介绍页（品牌为标书.com，含 `#enterprise` 锚点，可直接编辑） |
| `services.html` | 产品服务：标讯智能体、系统架构、AI 写作、查重、商务标与资信库 |
| `advantages.html` | 核心优势、查重优势、竞品横评、四大壁垒、即将上线能力、FAQ |
| `enterprise.html` | 企业版六项能力 |
| `enterprise-intro.html` | 企业版方案与价格子页（与首页同源，canonical 指向首页） |
| `images/enterprise-intro/` | 企业版介绍页的 13 张样张；`images/logo-icon.png`、`qrcode.png`、`favicon.ico` 与 `fonts/*.woff2` 亦为该页资源 |
| `about.html` | 公司介绍与本站说明 |
| `articles/index.html` | 资讯列表（带关键词筛选） |
| `articles/*.html` | 文章页 |
| `assets/css/style.css` | 全站基础样式 |
| `assets/js/main.js` | 移动端菜单、导航高亮、资讯筛选、页脚年份 |
| `data/articles.json` | 文章元数据索引（便于外部系统读取） |
| `sitemap.xml` / `robots.txt` | 搜索引擎收录配置 |
| `CNAME` | GitHub Pages 自定义域名：`xn--1jqr83d.com` |

## 如何新增一篇文章

1. 复制 `articles/biaoshu-chachong.html` 为 `articles/your-slug.html`。
2. 修改 `<title>`、`meta description`、`og:*`、`canonical` 及 JSON-LD 中的标题、日期与 URL。
3. 替换文章正文；保留目录、内部链接、上/下一篇导航结构。
4. 在 `articles/index.html` 的 `.article-grid` 中新增一张 `<article class="article-card" data-article-card>` 卡片。
5. 在 `data/articles.json` 数组开头追加一条元数据。
6. 在 `sitemap.xml` 增加一个 `<url>` 条目。

> 提示：文章卡片是静态 HTML，不是 JS 渲染——这样对搜索引擎更友好。筛选功能只作用于列表页。

## 如何更新首页

首页就是 `index.html`（企业版方案与价格页），可直接编辑；`enterprise-intro.html` 为同源子页，改动时建议同步。复刻改造脚本保存在克隆套件 `clones/biaoshu-enterprise/tools/rebrand_homepage.py`，可用于批量品牌替换。

首页锚点：`#home`（首屏）、`#features`（能力）、`#enterprise`（方案价格）、`#hybrid`（混合云版）、`#about`（关于我们）。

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
- 首页含 WebPage 结构化数据；文章页含 Article + BreadcrumbList；优势页含 FAQPage；列表页含 CollectionPage。
- 新增页面时同步更新 `sitemap.xml`。

## 内容免责说明

网站数据、指标与演示场景来自产品介绍材料，内容仅供参考，不构成采购承诺或效果保证；具体产品能力以官方说明为准。
