# md2docx

Markdown to DOCX converter using Pandoc.

## 安装

```bash
# 从源码安装
cd md2docx-cli
pip install -e .

# 或直接安装
pip install md2docx
```

## 使用

```bash
# 单文件转换
md2docx article.md

# 指定输出文件名
md2docx article.md -o mydoc.docx

# 使用模板
md2docx article.md -t academic

# 批量转换（目录）
md2docx ./notes/

# 批量转换（多个文件）
md2docx a.md b.md c.md -o output/

# 预览 HTML
md2docx article.md -p

# 详细日志
md2docx article.md -v
```

## 选项

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--output` | `-o` | 输出文件/目录 | 同名.docx |
| `--template` | `-t` | 模板 | default |
| `--standalone` | `-s` | 嵌入字体 | True |
| `--verbose` | `-v` | 详细日志 | False |
| `--preview` | `-p` | 预览 HTML | False |

## 模板

- `default` - Pandoc 标准样式
- `academic` - 学术论文格式
- `simple` - 简约风格
- `report` - 报告格式

## 配置文件

创建 `~/.md2docx/config.yaml`:

```yaml
template: academic
output_dir: ~/Documents
standalone: true
default_author: "Your Name"
```

## 依赖

- Python 3.8+
- [Pandoc](https://pandoc.org/)

安装 Pandoc:

```bash
# macOS
brew install pandoc

# Linux
apt install pandoc

# Windows
choco install pandoc
```

## License

MIT