#!/usr/bin/env python3
import markdown
import sys

def convert_md_to_html(md_file, html_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to HTML with extensions
    html_content = markdown.markdown(
        md_content, 
        extensions=['tables', 'fenced_code', 'codehilite', 'toc']
    )
    
    # Create a complete HTML document with styling
    full_html = f'''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>X（旧Twitter）アルゴリズム完全解説</title>
    <style>
        @page {{
            size: A4;
            margin: 20mm;
        }}
        body {{
            font-family: "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", "Meiryo", sans-serif;
            line-height: 1.8;
            color: #333;
            max-width: 210mm;
            margin: 0 auto;
            padding: 20px;
            font-size: 11pt;
        }}
        h1 {{
            color: #1da1f2;
            border-bottom: 3px solid #1da1f2;
            padding-bottom: 10px;
            font-size: 24pt;
        }}
        h2 {{
            color: #14171a;
            border-bottom: 2px solid #e1e8ed;
            padding-bottom: 8px;
            margin-top: 30px;
            font-size: 18pt;
        }}
        h3 {{
            color: #657786;
            margin-top: 25px;
            font-size: 14pt;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
            font-size: 10pt;
        }}
        th, td {{
            border: 1px solid #e1e8ed;
            padding: 10px 12px;
            text-align: left;
        }}
        th {{
            background-color: #f5f8fa;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #fafbfc;
        }}
        code {{
            background-color: #f5f8fa;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: "SF Mono", "Monaco", "Inconsolata", "Fira Code", monospace;
            font-size: 10pt;
        }}
        pre {{
            background-color: #282c34;
            color: #abb2bf;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            font-size: 9pt;
            line-height: 1.5;
        }}
        pre code {{
            background-color: transparent;
            padding: 0;
            color: inherit;
        }}
        blockquote {{
            border-left: 4px solid #1da1f2;
            margin: 15px 0;
            padding: 10px 20px;
            background-color: #f5f8fa;
        }}
        ul, ol {{
            padding-left: 25px;
        }}
        li {{
            margin: 5px 0;
        }}
        hr {{
            border: none;
            border-top: 2px solid #e1e8ed;
            margin: 30px 0;
        }}
        strong {{
            color: #14171a;
        }}
        .checklist {{
            list-style: none;
            padding-left: 0;
        }}
        .checklist li {{
            padding-left: 25px;
            position: relative;
        }}
        .checklist li:before {{
            content: "☐";
            position: absolute;
            left: 0;
        }}
        @media print {{
            body {{
                print-color-adjust: exact;
                -webkit-print-color-adjust: exact;
            }}
            pre {{
                white-space: pre-wrap;
                word-wrap: break-word;
            }}
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>
'''
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(full_html)
    
    print(f"HTML file created: {html_file}")

if __name__ == "__main__":
    convert_md_to_html(
        "Xアルゴリズム分析ドキュメント.md",
        "Xアルゴリズム分析ドキュメント.html"
    )
