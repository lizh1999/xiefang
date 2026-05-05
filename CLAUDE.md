# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

个人简历项目：HTML 单页简历排版 + Python PDF 导出工具。简历内容为中文，面向短视频编导/AIGC视频编导岗位。

## Commands

```bash
# 环境初始化
uv venv .venv
uv pip install -e . --python .venv/bin/python
.venv/bin/python -m playwright install chromium

# 导出 PDF（每次修改 resume.html 后运行）
.venv/bin/python scripts/export_pdf.py
```

## Architecture

- `resume.html` — 单文件简历，所有样式内联在 `<style>` 中，引用同目录 `photo.jpg`。页面固定为 A4 尺寸（210mm × 297mm），`overflow: hidden` 确保不超页。
- `scripts/export_pdf.py` — 使用 Playwright headless Chromium 将 HTML 渲染为 PDF，零边距 + `print_background=True` 保留背景色。
- `photo.jpg` — 证件照，从 docx 源文件提取。

## Design Constraints

- 配色方案为莫兰迪灰棕系，严格限制 3 色：主色 `#8B7D7B`、暖白底 `#F8F5F2`、正文 `#3D3D3D`。
- 简历必须控制在 1 页 A4 纸内，修改内容后需检查是否溢出。
- 修改 HTML 后应重新运行 `export_pdf.py` 验证 PDF 输出效果。
