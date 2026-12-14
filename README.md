# 游戏 Wiki

基于 [Astro](https://astro.build) + [Starlight](https://starlight.astro.build) 的静态文档站，支持 10 种语言（简体中文为默认根语言，另有繁體中文、English、日本語、한국어、Deutsch、Français、Español、Русский、Português (BR)），部署到 GitHub Pages。

## 常用命令

```bash
npm run dev      # 本地预览，默认 http://localhost:4321
npm run build    # 构建到 dist/
npm run preview  # 预览构建产物
```

dev 服务器也可以用后台模式（推荐，不占终端）：

```bash
npx astro dev --background   # 启动
npx astro dev status         # 看状态
npx astro dev logs           # 看日志
npx astro dev stop           # 停止
```

## 内容放在哪

| 语言 | 目录 | 访问地址 |
| --- | --- | --- |
| 简体中文（默认，根语言） | `src/content/docs/` | `/`、`/minerals` |
| English | `src/content/docs/en/` | `/en/`、`/en/minerals` |
| 繁體中文 | `src/content/docs/zh-Hant/` | `/zh-Hant/`、`/zh-Hant/minerals` |
| 日本語 | `src/content/docs/ja/` | `/ja/`、`/ja/minerals` |
| 한국어 | `src/content/docs/ko/` | `/ko/`、`/ko/minerals` |
| Deutsch | `src/content/docs/de/` | `/de/`、`/de/minerals` |
| Français | `src/content/docs/fr/` | `/fr/`、`/fr/minerals` |
| Español | `src/content/docs/es/` | `/es/`、`/es/minerals` |
| Русский | `src/content/docs/ru/` | `/ru/`、`/ru/minerals` |
| Português (BR) | `src/content/docs/pt-BR/` | `/pt-BR/`、`/pt-BR/minerals` |

简体中文是根语言，所以中文页面的 URL 不带语言前缀，其他语言带各自前缀。各语言用**相同的文件名**互为翻译：`achievements.md` 和 `en/achievements.md` 是同一页的两种语言（其他语言同理）。

没翻译的页面不用急着建——某语言访问不存在的页时，Starlight 会回退显示中文原文并提示「此页尚未翻译」。

## 语言入口

根路径 `/`（线上 `/abyssal-wiki/`）的 `index.html` 里有一段前端语言检测跳转脚本（只在根路径的 `head` 注入，见 `src/components/Head.astro` 的 `isRoot`）：优先读取用户在语言选择器里手动选过的语言（localStorage `abyssal-wiki-lang`），没有才按 `navigator.languages` / `navigator.language` 匹配；未命中或检测失败回退 `/en/`，匹配简体中文则留在根。脚本只在根路径触发一次（`location.replace`），带语言前缀的页面不注入跳转脚本、各自 URL 可直接访问；搜索引擎爬虫 UA 不跳转，`hreflang` 标签保持不变。

### 新增一个页面

1. 在 `src/content/docs/` 建 `新页面.md`，开头必须有 frontmatter：

   ```markdown
   ---
   title: 页面标题
   description: 一句话描述，会进搜索和 SEO
   ---

   正文……
   ```

2. 想让它在侧边栏出现，去 `astro.config.mjs` 的 `sidebar` 里加一行 `{ slug: '新页面' }`（slug 是不带扩展名的路径）。

需要用到 `Card`、`Tabs`、`Aside` 这类组件时，把文件后缀改成 `.mdx` 并在 frontmatter 下方先 import：

```mdx
---
title: 页面标题
---

import { Card, CardGrid } from '@astrojs/starlight/components';

<CardGrid>
  <Card title="标题" icon="pencil">内容</Card>
</CardGrid>
```

### 侧边栏

侧边栏写在 `astro.config.mjs` 的 `sidebar` 数组里。分组、折叠、自动生成整个目录都有，具体写法见 [Starlight 侧边栏文档](https://starlight.astro.build/guides/sidebar/)。

## 部署到 GitHub Pages

### 1. 建仓库并推送

```bash
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git branch -M main
git push -u origin main
```

### 2. 打开 Pages 的 Actions 来源

仓库页面 → **Settings** → **Pages** → **Build and deployment** → **Source** 选 **GitHub Actions**。

推送到 `main` 后 `.github/workflows/deploy.yml` 会自动构建发布。地址是：

- 项目站：`https://<用户名>.github.io/<仓库名>/`
- 用户站（仓库名叫 `<用户名>.github.io`）：`https://<用户名>.github.io/`

`site` 和 `base` 由 workflow 根据仓库信息自动注入，不用手填。

## 字体

站点用**思源宋体（Source Han Serif）**，和游戏内一致。字体已经子集化并自托管在 `public/fonts/`（源文件约 22 MB）。

- 固定分片 `SourceHanSerifCN-Nav/Latin`、`SourceHanSerifKR-Hangul/Nav` 在所有页面的 `head` 里全局声明（`astro.config.mjs` 的 `FONT_SHARDS`）
- 中文 / 繁体 / 日文页面按页分片：每页一份 `public/fonts/pages/<id>-Regular.woff2` + `-Bold.woff2`（185 页 + 404，共 370 个文件、约 44 MB）。页面只下载自己那两份，`src/components/Head.astro` 按路由从 `src/data/page-fonts.json` 注入 `@font-face` 与 `unicode-range`。全站 Han 大分片（`SourceHanSerifCN-Han-*.woff2`）只作兜底/dev 用
- 字体授权：SIL Open Font License 1.1，可自由使用与再分发
- 等宽场景（代码块）不走宋体，另配了 fallback 链

**要注意的一点**：每页的字符集只包含构建时该页出现的汉字（含属性文字、内联脚本）和 `dist` 下 JS 里的 CJK 字符（搜索弹窗等）。以后新增页面或内容出现没收录的汉字 / 新页面还没生成字体分片时，会回退到系统宋体或全站 Han 兜底分片。补的方法是先构建、再重跑一次字体流程、再构建：

```bash
npx astro build
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build-fonts.ps1
npx astro build
```

`build-fonts.ps1` 会调用 `gen-font-shards.py`（生成每页字符集与 `src/data/page-fonts.json`）和 `build-font-pages.py`（子集化，带缓存，只重做字符集变了的页）。检查用 `python scripts/check-font-coverage.py`（缺字必须为 0）。

需要 Python 3 + `fonttools` + `brotli`（`python -m pip install fonttools brotli`）。源字体 `.otf` 放在 `.tools/fonts/`（不进仓库），丢了重新从 [source-han-serif](https://github.com/adobe-fonts/source-han-serif) 下载 `SubsetOTF/CN/` 下的 Regular 和 Bold 即可。脚本 `build-fonts.ps1` 必须保留 **UTF-8 BOM**（Windows PowerShell 5.1 读无 BOM 的 UTF-8 中文注释会解析失败）。

## 两个容易踩的地方

**1. `base` 会让本地 dev 的 `/` 变 404。**
GitHub Pages 项目站需要 `base: '/仓库名'`，但一旦设上，本地 dev 也要访问 `/仓库名/` 才是首页，直接开 `localhost:4321/` 就 404。所以这个项目把 `base` 交给环境变量 `SITE_BASE` 控制：本地不设，构建时由 workflow 注入。本地想模拟线上路径可以这样跑：

```bash
# PowerShell
$env:SITE_BASE="/你的仓库名"; npm run dev
```

**2. 页面里的内部链接用相对路径。**
写了 `/mechanics` 这种绝对路径的链接，在 `base` 生效后会指错地方。用 `mechanics`（相对）或 `{import.meta.env.BASE_URL}mechanics` 更稳。侧边栏的 `slug` 由 Starlight 自己处理，不用管。

## 技术栈版本

- Astro 7.5.1
- @astrojs/starlight 0.43.3
- Node 24（`@astrojs/mdx` 要求 ≥ 22.23.4）
