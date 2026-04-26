#!/usr/bin/env python3
"""
md2docx - Markdown to DOCX CLI Tool
Usage: md2docx <input> [options]
"""

import os
import sys
import time
from pathlib import Path

import click
import yaml

from md2docx.converter import Converter


# 默认配置路径
DEFAULT_CONFIG_PATH = Path.home() / ".md2docx" / "config.yaml"


def load_config() -> dict:
    """加载配置文件"""
    config = {}
    
    # 加载默认配置
    if DEFAULT_CONFIG_PATH.exists():
        try:
            with open(DEFAULT_CONFIG_PATH, "r", encoding="utf-8") as f:
                config = yaml.safe_load(f) or {}
        except Exception as e:
            click.echo(f"⚠ Failed to load config: {e}", err=True)
            
    return config


def get_output_path(input_path: Path, output: str, is_directory: bool) -> str:
    """确定输出路径"""
    if is_directory:
        return output  # 目录模式，output 已是目录
    elif output:
        return output  # 指定了输出路径
    else:
        # 默认：同目录同名
        return str(input_path.with_suffix(".docx"))


@click.command()
@click.argument("input_path", type=click.Path(exists=False))
@click.option(
    "-o", "--output",
    help="Output file or directory (default: same name with .docx)"
)
@click.option(
    "-t", "--template",
    type=click.Choice(["default", "academic", "simple", "report"]),
    default="default",
    help="DOCX template (default: default)"
)
@click.option(
    "-s", "--standalone/--no-standalone",
    default=True,
    help="Generate standalone file with embedded fonts (default: True)"
)
@click.option(
    "-v", "--verbose",
    is_flag=True,
    help="Show detailed logs"
)
@click.option(
    "-p", "--preview",
    is_flag=True,
    help="Preview HTML before converting"
)
@click.option(
    "--config",
    type=click.Path(exists=True),
    help="Custom config file path"
)
def main(
    input_path: str,
    output: str,
    template: str,
    standalone: bool,
    verbose: bool,
    preview: bool,
    config: str
):
    """
    md2docx - Convert Markdown to DOCX using Pandoc
    
    Examples:
    
    \b
      md2docx article.md                    # Basic conversion
      md2docx article.md -o mydoc.docx      # Custom output name
      md2docx article.md -t academic        # Use academic template
      md2docx ./notes/                      # Convert all .md in directory
      md2docx a.md b.md c.md -o output/     # Batch convert
    """
    start_time = time.time()
    
    # 加载配置
    cfg = load_config()
    if config:
        # 加载自定义配置
        with open(config, "r", encoding="utf-8") as f:
            cfg.update(yaml.safe_load(f) or {})
    
    # 命令行参数覆盖配置
    cfg["template"] = template
    cfg["standalone"] = standalone
    cfg["verbose"] = verbose
    
    if verbose:
        click.echo("=" * 50)
        click.echo("md2docx - Markdown to DOCX Converter")
        click.echo("=" * 50)
        click.echo(f"Template: {template}")
        click.echo(f"Standalone: {standalone}")
        click.echo(f"Input: {input_path}")
        if output:
            click.echo(f"Output: {output}")
        click.echo("-" * 50)
    
    # 初始化转换器
    converter = Converter(
        template=template,
        standalone=standalone,
        verbose=verbose,
        config=cfg
    )
    
    input_p = Path(input_path)
    
    try:
        # 判断输入类型
        if input_p.is_dir():
            # 目录模式
            results = converter.convert_directory(
                str(input_p),
                output
            )
            if results:
                click.echo(f"\n✓ Conversion complete: {len(results)} file(s)")
            else:
                click.echo("\n⚠ No files converted")
                
        else:
            # 单文件或文件列表
            # 处理多个文件的情况（通过 shell 展开）
            md_files = []
            
            # 检查是否是文件列表（通过 glob）
            if "*" in input_path or "?" in input_path:
                # glob 模式
                parent = input_p.parent
                pattern = input_p.name
                md_files = list(parent.glob(pattern))
            elif input_p.suffix.lower() in [".md", ".markdown"]:
                # 单个文件
                md_files = [input_p]
            else:
                click.echo(f"❌ Error: Not a markdown file: {input_path}", err=True)
                sys.exit(1)
                
            if len(md_files) == 1:
                # 单文件转换
                out_path = get_output_path(md_files[0], output, False)
                result = converter.convert(md_files[0], out_path)
                
                if preview:
                    # 简单预览（用 pandoc 转 html）
                    import subprocess
                    html_cmd = [
                        "pandoc",
                        str(md_files[0]),
                        "-t", "html",
                        "-f", f"markdown{Converter.PANDOC_EXTENSIONS}"
                    ]
                    html_result = subprocess.run(
                        html_cmd, capture_output=True, text=True
                    )
                    click.echo("\n--- HTML Preview ---")
                    click.echo(html_result.stdout[:2000])
                    click.echo("... (truncated)")
                    click.echo("--- End Preview ---\n")
                
                click.echo(f"✓ {md_files[0].name} → {Path(result).name}")
                
            else:
                # 批量转换
                output_dir = output or str(input_p.parent)
                results = converter.convert_batch(
                    [str(f) for f in md_files],
                    output_dir
                )
                
                if results:
                    click.echo(f"\n✓ Batch conversion complete: {len(results)} file(s)")
                else:
                    click.echo("\n⚠ No files converted")
                    
    except FileNotFoundError as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        if verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)
    
    # 耗时统计
    elapsed = time.time() - start_time
    if verbose:
        click.echo(f"\n⏱ Total time: {elapsed:.2f}s")


if __name__ == "__main__":
    main()