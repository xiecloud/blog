#!/usr/bin/env python3
"""
博客文章 AI 润色与 SEO 优化脚本
自动处理 Markdown 文件，添加 SEO 元数据和结构化数据
"""

import os
import re
import json
import yaml
from pathlib import Path
from datetime import datetime
import argparse

def extract_front_matter(content):
    """提取 YAML front matter"""
    pattern = r'^---\s*\n(.*?)\n---\s*\n'
    match = re.match(pattern, content, re.DOTALL)
    if match:
        return yaml.safe_load(match.group(1)), content[match.end():]
    return {}, content

def generate_description(content, max_length=160):
    """从内容生成描述"""
    # 移除 Markdown 标记
    text = re.sub(r'[#*`\[\]\(\)]', '', content)
    text = re.sub(r'\s+', ' ', text).strip()
    
    # 取前160个字符
    if len(text) > max_length:
        return text[:max_length-3] + '...'
    return text

def generate_faq(content):
    """从内容生成 FAQ"""
    faq = []
    
    # 查找标题作为问题
    headings = re.findall(r'^##+\s+(.+)$', content, re.MULTILINE)
    
    for heading in headings[:5]:  # 最多5个FAQ
        # 查找该标题下的内容
        pattern = rf'^##+\s+{re.escape(heading)}\s*\n(.*?)(?=^##|\Z)'
        match = re.search(pattern, content, re.MULTILINE | re.DOTALL)
        
        if match:
            answer = match.group(1).strip()
            # 限制答案长度
            if len(answer) > 300:
                answer = answer[:297] + '...'
            
            faq.append({
                'question': heading,
                'answer': answer.replace('\n', ' ').replace('"', '\\"')
            })
    
    return faq

def process_post(file_path):
    """处理单篇文章"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 提取 front matter 和正文
    front_matter, body = extract_front_matter(content)
    
    if not front_matter:
        print(f"跳过: {file_path} (无 front matter)")
        return
    
    # 自动填充缺失字段
    if 'description' not in front_matter or not front_matter['description']:
        front_matter['description'] = generate_description(body)
        print(f"  ✓ 生成描述: {front_matter['description'][:50]}...")
    
    if 'faq' not in front_matter:
        front_matter['faq'] = generate_faq(body)
        if front_matter['faq']:
            print(f"  ✓ 生成 FAQ: {len(front_matter['faq'])} 个问题")
    
    # 更新时间
    front_matter['lastmod'] = datetime.now().isoformat()
    
    # 重新组装文件
    new_content = '---\n'
    new_content += yaml.dump(front_matter, allow_unicode=True, sort_keys=False)
    new_content += '---\n'
    new_content += body
    
    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✓ 已处理: {file_path}")

def main():
    parser = argparse.ArgumentParser(description='博客文章 SEO 优化工具')
    parser.add_argument('path', nargs='?', default='content/posts', 
                        help='文章目录路径 (默认: content/posts)')
    parser.add_argument('--watch', '-w', action='store_true',
                        help='监视模式，自动处理新文件')
    
    args = parser.parse_args()
    
    posts_dir = Path(args.path)
    
    if not posts_dir.exists():
        print(f"错误: 目录不存在 {posts_dir}")
        return
    
    print(f"扫描目录: {posts_dir}")
    
    # 处理所有 markdown 文件
    for md_file in posts_dir.rglob('*.md'):
        process_post(md_file)
    
    print("\n✅ 所有文章处理完成!")

if __name__ == '__main__':
    main()