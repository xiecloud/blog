# 使用说明

## 快速开始

### 1. 安装 Hugo

```bash
# macOS
brew install hugo

# Windows
choco install hugo-extended

# Ubuntu
sudo apt install hugo
```

### 2. 克隆仓库并安装主题

```bash
git clone https://github.com/yourusername/blog.git
cd blog
./scripts/install-theme.sh
```

### 3. 本地预览

```bash
hugo server -D
```

访问 http://localhost:1313

### 4. 新建文章

```bash
hugo new content posts/my-post.md
```

### 5. SEO 优化

```bash
python3 scripts/seo-optimize.py
```

### 6. 部署

```bash
git add .
git commit -m "Add new post"
git push origin main
```

自动部署到 Cloudflare Pages。

---

## 配置 Cloudflare Pages

1. 在 Cloudflare Dashboard 创建 Pages 项目
2. 连接 GitHub 仓库
3. 设置构建命令：`hugo --minify`
4. 设置输出目录：`public`
5. 添加环境变量（可选）：
   - `HUGO_VERSION`: `0.123.0`

---

## 写作规范

### Front Matter 模板

```yaml
---
title: "文章标题"
date: 2026-02-25T10:00:00+08:00
draft: false
categories: ["美国留学"]
tags: ["申请攻略", "硕士申请"]
author: "谢老师"
description: ""  # 留空，SEO脚本会自动生成
featured_image: "/images/featured.jpg"
faq: []  # 留空，SEO脚本会自动生成
---
```

---

## 自动化流程

```
你写 Markdown → 推送 GitHub → Cloudflare 自动构建 → 网站上线
     ↓
SEO脚本自动生成:
- JSON-LD Schema
- 站点地图
- RSS Feed
- Open Graph 标签
- FAQ 结构化数据
```