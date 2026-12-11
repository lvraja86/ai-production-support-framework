#!/usr/bin/env python3
"""
Extract text from .docx files by treating them as ZIP archives.
This doesn't require any external libraries - uses only standard library.
"""

import zipfile
import xml.etree.ElementTree as ET
import sys
import os
from pathlib import Path


def extract_text_from_docx(docx_path):
    """
    Extract text from a .docx file by parsing the XML structure.
    
    Args:
        docx_path: Path to the .docx file
    
    Returns:
        Extracted text as a string
    """
    docx_path = Path(docx_path)
    
    if not docx_path.exists():
        print(f"Error: File not found: {docx_path}")
        return None
    
    try:
        # .docx files are ZIP archives
        with zipfile.ZipFile(docx_path, 'r') as zip_ref:
            # The main content is in word/document.xml
            xml_content = zip_ref.read('word/document.xml')
        
        # Parse the XML
        root = ET.fromstring(xml_content)
        
        # Define the namespace
        namespace = {
            'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        }
        
        # Extract all text elements
        text_elements = root.findall('.//w:t', namespace)
        
        # Combine text
        text_parts = []
        for elem in text_elements:
            if elem.text:
                text_parts.append(elem.text)
        
        return ''.join(text_parts)
        
    except Exception as e:
        print(f"Error extracting text: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract-docx-zip.py <docx_file> [output_file]")
        print("Example: python extract-docx-zip.py document.docx document.txt")
        sys.exit(1)
    
    docx_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    text = extract_text_from_docx(docx_file)
    
    if text is None:
        sys.exit(1)
    
    if output_file:
        Path(output_file).write_text(text, encoding='utf-8')
        print(f"Text extracted and saved to: {output_file}")
    else:
        print(text)
    
    print(f"Extracted {len(text)} characters")


if __name__ == "__main__":
    main()
