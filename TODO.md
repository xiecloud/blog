# 下一步操作清单

## 1. 创建 GitHub 仓库

```bash
cd /root/.openclaw/workspace/blog
git init
git add .
git commit -m "Initial commit: Hugo blog setup"
```

然后去 GitHub 创建仓库，推送代码：
```bash
git remote add origin https://github.com/YOUR_USERNAME/blog.git
git branch -M main
git push -u origin main
```

## 2. 配置 Cloudflare Pages

1. 登录 https://dash.cloudflare.com
2. 点击 "Pages" → "Create a project"
3. 选择 "Connect to Git"
4. 授权 GitHub，选择你的博客仓库
5. 构建设置：
   - Framework preset: Hugo
   - Build command: `hugo --minify`
   - Build output directory: `public`
6. 点击 "Save and Deploy"

## 3. 配置自定义域名（可选）

1. 在 Cloudflare Pages 项目设置中添加自定义域名
2. 在 DNS 中添加 CNAME 记录指向你的 Pages 域名

## 4. 开始写作

```bash
# 新建文章
hugo new content posts/my-first-post.md

# 本地预览
hugo server -D

# SEO 优化
python3 scripts/seo-optimize.py content/posts

# 提交并部署
git add .
git commit -m "Add new post"
git push
```

## 5. 自动化增强（可选）

可以设置 OpenClaw 自动：
- 监控 `content/posts` 目录变化
- 自动运行 SEO 优化脚本
- 自动提交到 GitHub

需要我帮你配置吗？