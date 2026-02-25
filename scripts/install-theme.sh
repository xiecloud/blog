#!/bin/bash
# 安装主题
set -e

cd /root/.openclaw/workspace/blog

# 克隆 ananke 主题
echo "Installing Hugo theme..."
git submodule add https://github.com/theNewDynamic/gohugo-theme-ananke.git themes/ananke || true

# 初始化子模块
git submodule update --init --recursive

echo "Theme installed successfully!"