#!/usr/bin/env python3
"""
Markdown to DOCX Converter using Pandoc
"""

import os
import sys
import subprocess
import tempfile
import shutil
from pathlib import Path
from typing import Optional, List


class Converter:
    """Convert Markdown to DOCX using Pandoc"""

    # 可用的模板
    TEMPLATES = ["default", "academic", "simple", "report"]
    
    # Pandoc 扩展
    PANDOC_EXTENSIONS = "+raw_html+tex_math_dollars+footnotes+inline_code_attributes"
    
    # 默认 pandoc 参数
    DEFAULT_PANDOC_ARGS = [
        "--standalone",
        "--toc",  # 目录
        "--toc-depth=3",
    ]

    def __init__(
        self,
        template: str = "default",
        standalone: bool = True,
        verbose: bool = False,
        config: Optional[dict] = None
    ):
        """
        初始化转换器
        
        Args:
            template: 模板名称
            standalone: 是否生成独立文件
            verbose: 是否显示详细日志
            config: 配置字典
        """
        self.template = template if template in self.TEMPLATES else "default"
        self.standalone = standalone
        self.verbose = verbose
        self.config = config or {}
        
        # 检查 pandoc 是否安装
        self._check_pandoc()
        
        # 设置模板路径
        self.template_dir = Path(__file__).parent / "templates"
        
    def _check_pandoc(self):
        """检查 pandoc 是否安装"""
        try:
            result = subprocess.run(
                ["pandoc", "--version"],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                raise RuntimeError("Pandoc not found")
            if self.verbose:
                print(f"✓ Pandoc {result.stdout.split()[1]} detected")
        except FileNotFoundError:
            print("❌ Error: Pandoc not found. Please install:")
            print("   brew install pandoc    # macOS")
            print("   apt install pandoc     # Linux")
            print("   choco install pandoc   # Windows")
            sys.exit(1)
            
    def _get_template_args(self) -> List[str]:
        """获取模板参数"""
        # 先检查用户模板目录
        user_template_dir = Path.home() / ".md2docx" / "templates"
        
        # 内置模板
        builtin_template = self.template_dir / f"{self.template}.docx"
        user_template = user_template_dir / f"{self.template}.docx"
        
        if user_template.exists():
            return ["--reference-doc", str(user_template)]
        elif builtin_template.exists():
            return ["--reference-doc", str(builtin_template)]
        else:
            # 使用 pandoc 默认模板
            if self.verbose:
                print(f"⚠ Template '{self.template}' not found, using default")
            return []

    def convert(
        self,
        input_file: str,
        output_file: Optional[str] = None
    ) -> str:
        """
        转换单个 Markdown 文件
        
        Args:
            input_file: 输入的 .md 文件路径
            output_file: 输出的 .docx 文件路径（可选）
            
        Returns:
            输出文件路径
        """
        input_path = Path(input_file)
        
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")
            
        if input_path.suffix.lower() not in [".md", ".markdown"]:
            raise ValueError(f"Expected .md file, got: {input_path.suffix}")
            
        # 默认输出文件名
        if output_file is None:
            output_file = input_path.with_suffix(".docx")
        else:
            output_file = Path(output_file)
            
        # 构建 pandoc 命令
        cmd = ["pandoc"]
        
        # 输入文件
        cmd.append(str(input_path))
        
        # 输出文件
        cmd.extend(["-o", str(output_file)])
        
        # 格式
        cmd.extend(["-t", "docx"])
        
        # 扩展
        cmd.extend(["-f", f"markdown{self.PANDOC_EXTENSIONS}"])
        
        # 模板
        cmd.extend(self._get_template_args())
        
        # 其他参数
        if self.standalone:
            cmd.append("--standalone")
            
        # 目录（默认开启）
        cmd.extend(["--toc", "--toc-depth=3"])
        
        # 作者（如果配置了）
        if "default_author" in self.config:
            cmd.extend(["--metadata", f"author={self.config['default_author']}"])
            
        if self.verbose:
            print(f"Executing: {' '.join(cmd)}")
            
        # 执行转换
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            if self.verbose and result.stderr:
                print(f"Pandoc: {result.stderr}")
                
            return str(output_file)
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Conversion failed: {e.stderr}")
            raise
            
    def convert_batch(
        self,
        input_files: List[str],
        output_dir: Optional[str] = None
    ) -> List[str]:
        """
        批量转换多个文件
        
        Args:
            input_files: 输入文件列表
            output_dir: 输出目录（可选）
            
        Returns:
            输出的文件路径列表
        """
        results = []
        output_dir = Path(output_dir) if output_dir else None
        
        for input_file in input_files:
            input_path = Path(input_file)
            
            if output_dir:
                # 输出到指定目录，保持文件名
                output_file = output_dir / input_path.with_suffix(".docx").name
                output_file.parent.mkdir(parents=True, exist_ok=True)
            else:
                # 输出到同目录
                output_file = input_path.with_suffix(".docx")
                
            try:
                result = self.convert(input_file, output_file)
                results.append(result)
                print(f"✓ {input_path.name} → {Path(result).name}")
            except Exception as e:
                print(f"❌ {input_path.name}: {e}")
                
        return results
        
    def convert_directory(
        self,
        input_dir: str,
        output_dir: Optional[str] = None,
        pattern: str = "*.md"
    ) -> List[str]:
        """
        转换目录下所有匹配的 Markdown 文件
        
        Args:
            input_dir: 输入目录
            output_dir: 输出目录（可选）
            pattern: 文件匹配模式
            
        Returns:
            输出的文件路径列表
        """
        input_path = Path(input_dir)
        
        if not input_path.is_dir():
            raise ValueError(f"Not a directory: {input_dir}")
            
        # 查找所有 markdown 文件
        md_files = list(input_path.glob(pattern))
        
        if not md_files:
            print(f"⚠ No files matching '{pattern}' found in {input_dir}")
            return []
            
        # 设置输出目录
        if output_dir:
            output_path = Path(output_dir)
        else:
            output_path = input_path
            
        print(f"Found {len(md_files)} file(s), starting conversion...")
        
        return self.convert_batch(
            [str(f) for f in md_files],
            str(output_path)
        )