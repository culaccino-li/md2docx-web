# md2docx

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?style=flat-square" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License">
  <img src="https://img.shields.io/badge/Pandoc-3.9-orange?style=flat-square" alt="Pandoc">
</p>

> Markdown to DOCX converter using Pandoc | 使用 Pandoc 将 Markdown 转换为 DOCX

[English](#english) | [中文](#中文)

---

## 📚 English

### Overview

md2docx is a powerful command-line tool that converts Markdown files to Microsoft Word documents (DOCX) using [Pandoc](https://pandoc.org/). It supports full Markdown syntax including tables, footnotes, code blocks, and more.

### Features

- ✅ **Single file conversion** - Convert one Markdown file to DOCX
- ✅ **Batch conversion** - Convert multiple files or entire directories
- ✅ **Template support** - Multiple document templates (default, academic, simple, report)
- ✅ **Full Markdown support** - Tables, footnotes, code blocks, images, math formulas
- ✅ **Configuration file** - Custom default settings via YAML config
- ✅ **Standalone output** - Embed fonts for portable documents
- ✅ **HTML preview** - Preview conversion before saving
- ✅ **Verbose logging** - Detailed output for debugging

### Installation

#### Prerequisites

- **Python 3.8+**
- **Pandoc** (version 2.0 or higher recommended)

Install Pandoc:

```bash
# macOS
brew install pandoc

# Linux (Ubuntu/Debian)
sudo apt install pandoc

# Linux (Fedora/RHEL)
sudo dnf install pandoc

# Windows
choco install pandoc
```

#### Install md2docx

```bash
# Clone the repository
git clone https://github.com/culaccino-li/md2docx-web.git
cd md2docx-web

# Install in development mode
pip install -e .

# Or install directly from PyPI (coming soon)
pip install md2docx
```

### Usage

#### Basic Conversion

```bash
# Convert single file (output: article.docx)
md2docx article.md
```

#### Specify Output

```bash
# Custom output filename
md2docx article.md -o mydocument.docx

# Output to specific directory
md2docx article.md -o ~/Documents/output/
```

#### Template Selection

```bash
# Use academic template (Times New Roman, title page)
md2docx article.md -t academic

# Use simple template (clean, minimal)
md2docx article.md -t simple

# Use report template (with headers/footers)
md2docx article.md -t report
```

#### Batch Conversion

```bash
# Convert all .md files in a directory
md2docx ./notes/

# Convert multiple specific files
md2docx a.md b.md c.md -o output/

# Convert with glob pattern
md2docx "*.md" -o output/
```

#### Advanced Options

```bash
# Preview HTML before converting
md2docx article.md -p

# Verbose mode (show detailed logs)
md2docx article.md -v

# Disable standalone output (smaller file, no embedded fonts)
md2docx article.md --no-standalone

# Use custom config file
md2docx article.md --config /path/to/config.yaml
```

### Command Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--output` | `-o` | Output file or directory | Same name as input |
| `--template` | `-t` | Document template | default |
| `--standalone` | `-s` | Embed fonts for portability | True |
| `--verbose` | `-v` | Show detailed logs | False |
| `--preview` | `-p` | Preview HTML before converting | False |
| `--config` | - | Custom config file path | None |

### Templates

| Template | Description |
|----------|-------------|
| `default` | Pandoc standard styling |
| `academic` | Academic paper format (Times New Roman, title page) |
| `simple` | Clean, minimal styling |
| `report` | Report format with headers and footers |

### Configuration File

Create a configuration file at `~/.md2docx/config.yaml`:

```yaml
# Default template
template: academic

# Default output directory
output_dir: ~/Documents

# Embed fonts for portability
standalone: true

# Default author for document metadata
default_author: "Your Name"

# Default language
default_lang: zh-CN

# Table of contents
toc: true
toc_depth: 3
```

### Supported Markdown Syntax

| Syntax | Support |
|--------|---------|
| Headings (# - ######) | ✅ |
| Bold, Italic, Strikethrough | ✅ |
| Ordered & Unordered Lists | ✅ |
| Code blocks with syntax highlighting | ✅ |
| Tables | ✅ |
| Footnotes | ✅ |
| Images (local & remote) | ✅ |
| Links | ✅ |
| Blockquotes | ✅ |
| Horizontal rules | ✅ |
| LaTeX Math formulas | ✅ |
| YAML metadata | ✅ |

### Development

```bash
# Clone repository
git clone https://github.com/culaccino-li/md2docx-web.git
cd md2docx-web

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run in development mode
pip install -e .
```

### License

MIT License - See [LICENSE](LICENSE) for details.

---

## 📚 中文

### 项目简介

md2docx 是一个强大的命令行工具，利用 [Pandoc](https://pandoc.org/) 将 Markdown 文件转换为 Microsoft Word 文档（DOCX）。它完整支持 Markdown 语法，包括表格、脚注、代码块、图片、数学公式等。

### 功能特性

- ✅ **单文件转换** - 将 Markdown 文件转换为 DOCX
- ✅ **批量转换** - 转换多个文件或整个目录
- ✅ **模板支持** - 多种文档模板（default、academic、simple、report）
- ✅ **完整 Markdown 支持** - 表格、脚注、代码块、图片、数学公式
- ✅ **配置文件** - 通过 YAML 配置自定义默认设置
- ✅ **独立输出** - 嵌入字体，生成便携文档
- ✅ **HTML 预览** - 转换前预览效果
- ✅ **详细日志** - 显示调试信息

### 安装

#### 前置要求

- **Python 3.8+**
- **Pandoc**（建议 2.0 以上版本）

安装 Pandoc：

```bash
# macOS
brew install pandoc

# Linux (Ubuntu/Debian)
sudo apt install pandoc

# Linux (Fedora/RHEL)
sudo dnf install pandoc

# Windows
choco install pandoc
```

#### 安装 md2docx

```bash
# 克隆仓库
git clone https://github.com/culaccino-li/md2docx-web.git
cd md2docx-web

# 开发模式安装
pip install -e .

# 或直接从 PyPI 安装（即将上线）
pip install md2docx
```

### 使用方法

#### 基本转换

```bash
# 转换单个文件（输出：article.docx）
md2docx article.md
```

#### 指定输出

```bash
# 自定义输出文件名
md2docx article.md -o mydocument.docx

# 输出到指定目录
md2docx article.md -o ~/Documents/output/
```

#### 选择模板

```bash
# 使用学术模板（Times New Roman，带标题页）
md2docx article.md -t academic

# 使用简约模板（简洁风格）
md2docx article.md -t simple

# 使用报告模板（带页眉页脚）
md2docx article.md -t report
```

#### 批量转换

```bash
# 转换目录中所有 .md 文件
md2docx ./notes/

# 转换多个指定文件
md2docx a.md b.md c.md -o output/

# 使用通配符转换
md2docx "*.md" -o output/
```

#### 高级选项

```bash
# 转换前预览 HTML
md2docx article.md -p

# 详细模式（显示详细日志）
md2docx article.md -v

# 禁用独立输出（文件更小，不嵌入字体）
md2docx article.md --no-standalone

# 使用自定义配置文件
md2docx article.md --config /path/to/config.yaml
```

### 命令选项

| 选项 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--output` | `-o` | 输出文件或目录 | 与输入同名 |
| `--template` | `-t` | 文档模板 | default |
| `--standalone` | `-s` | 嵌入字体以便携带 | True |
| `--verbose` | `-v` | 显示详细日志 | False |
| `--preview` | `-p` | 转换前预览 HTML | False |
| `--config` | - | 自定义配置文件路径 | 无 |

### 模板说明

| 模板 | 说明 |
|------|------|
| `default` | Pandoc 标准样式 |
| `academic` | 学术论文格式（Times New Roman，标题页） |
| `simple` | 简洁风格 |
| `report` | 报告格式（带页眉页脚） |

### 配置文件

在 `~/.md2docx/config.yaml` 创建配置文件：

```yaml
# 默认模板
template: academic

# 默认输出目录
output_dir: ~/Documents

# 嵌入字体以便携带
standalone: true

# 默认作者（文档属性）
default_author: "你的名字"

# 默认语言
default_lang: zh-CN

# 目录
toc: true
toc_depth: 3
```

### 支持的 Markdown 语法

| 语法 | 支持情况 |
|------|---------|
| 标题（# - ######） | ✅ |
| 粗体、斜体、删除线 | ✅ |
| 有序和无序列表 | ✅ |
| 带语法高亮的代码块 | ✅ |
| 表格 | ✅ |
| 脚注 | ✅ |
| 图片（本地和远程） | ✅ |
| 链接 | ✅ |
| 引用块 | ✅ |
| 水平线 | ✅ |
| LaTeX 数学公式 | ✅ |
| YAML 元数据 | ✅ |

### 开发指南

```bash
# 克隆仓库
git clone https://github.com/culaccino-li/md2docx-web.git
cd md2docx-web

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# 安装依赖
pip install -r requirements.txt

# 开发模式安装
pip install -e .
```

### 许可证

MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/culaccino-li">culaccino-li</a>
</p>