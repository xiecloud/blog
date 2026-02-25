# 谢老师留学手记

基于 Hugo + Cloudflare Pages 的静态博客，专注于留学申请经验分享。

## 快速开始

### 1. 安装依赖

```bash
# 安装 Hugo (Extended 版本)
# macOS
brew install hugo

# Windows (via Chocolatey)
choco install hugo-extended

# Linux
sudo apt install hugo
```

### 2. 安装主题

```bash
cd blog
chmod +x scripts/install-theme.sh
./scripts/install-theme.sh
```

### 3. 本地预览

```bash
hugo server -D
```

访问 http://localhost:1313

### 4. 新建文章

```bash
hugo new content posts/my-first-post.md
```

### 5. 部署

推送到 GitHub main 分支，自动部署到 Cloudflare Pages。

## 写作规范

### 文章 Front Matter 模板

```yaml
---
title: "文章标题"
date: 2026-02-25T10:00:00+08:00
draft: false
categories: ["美国留学"]
tags: ["申请攻略", "硕士申请"]
author: "谢老师"
description: "文章摘要，用于SEO"
featured_image: "/images/featured.jpg"
---
```

### 自动 SEO 功能

- 自动生成 JSON-LD Schema
- 自动生成站点地图
- 自动生成 RSS Feed
- 自动生成 Open Graph 标签

## 目录结构

```
blog/
├── archetypes/          # 文章模板
├── assets/              # 需要处理的资源
├── content/             # 网站内容
│   └── posts/           # 博客文章
├── data/                # 数据文件
├── layouts/             # HTML 模板
├── static/              # 静态文件
├── themes/              # 主题
├── config.toml          # 站点配置
└── README.md
```

## 技术栈

- **静态生成器**: Hugo
- **主题**: Ananke (可定制)
- **托管**: Cloudflare Pages
- **CI/CD**: GitHub Actions
- **CDN**: Cloudflare

## 许可证

MIT