#!/usr/bin/env python3
"""
Script to convert .docx files to markdown format for processing.
Requires python-docx package: pip install python-docx
"""

import sys
import os
from pathlib import Path

try:
    from docx import Document
except ImportError:
    print("Error: python-docx package not installed.")
    print("Install it with: pip install python-docx")
    sys.exit(1)


def docx_to_markdown(docx_path, output_path=None):
    """
    Convert a .docx file to markdown format.
    
    Args:
        docx_path: Path to the .docx file
        output_path: Optional output path. If not provided, uses same name with .md extension
    """
    docx_path = Path(docx_path)
    
    if not docx_path.exists():
        print(f"Error: File not found: {docx_path}")
        return False
    
    if output_path is None:
        output_path = docx_path.with_suffix('.md')
    else:
        output_path = Path(output_path)
    
    try:
        doc = Document(docx_path)
        
        markdown_content = []
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                markdown_content.append("")
                continue
            
            # Handle headings based on style
            style_name = para.style.name.lower()
            if 'heading 1' in style_name:
                markdown_content.append(f"# {text}")
            elif 'heading 2' in style_name:
                markdown_content.append(f"## {text}")
            elif 'heading 3' in style_name:
                markdown_content.append(f"### {text}")
            elif 'heading 4' in style_name:
                markdown_content.append(f"#### {text}")
            elif 'heading 5' in style_name:
                markdown_content.append(f"##### {text}")
            elif 'heading 6' in style_name:
                markdown_content.append(f"###### {text}")
            else:
                markdown_content.append(text)
        
        # Handle tables
        for table in doc.tables:
            markdown_content.append("")
            for i, row in enumerate(table.rows):
                row_text = " | ".join(cell.text.strip() for cell in row.cells)
                if i == 0:
                    markdown_content.append(f"| {row_text} |")
                    markdown_content.append("| " + " | ".join("---" for _ in row.cells) + " |")
                else:
                    markdown_content.append(f"| {row_text} |")
            markdown_content.append("")
        
        output_path.write_text("\n".join(markdown_content), encoding='utf-8')
        print(f"Successfully converted: {docx_path} -> {output_path}")
        return True
        
    except Exception as e:
        print(f"Error converting {docx_path}: {e}")
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python convert-docx.py <docx_file> [output_file]")
        print("Example: python convert-docx.py document.docx document.md")
        sys.exit(1)
    
    docx_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = docx_to_markdown(docx_file, output_file)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
