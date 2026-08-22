import re
import sys
import os

def md_to_html(md_path, html_path, title):
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    html_content = []
    in_list = False
    in_table = False
    table_header = True
    in_code = False

    for line in lines:
        stripped = line.strip()

        # Handle Code/Diagram Block Start/End
        if stripped.startswith('```'):
            if not in_code:
                in_code = True
                html_content.append('<pre><code>')
            else:
                in_code = False
                html_content.append('</code></pre>')
            continue

        if in_code:
            # Escape HTML characters inside code blocks
            escaped = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            html_content.append(escaped)
            continue

        # Handle Table
        if stripped.startswith('|'):
            if not in_table:
                in_table = True
                html_content.append('<div class="table-container"><table>')
                table_header = True

            # Skip separator line like |---|---|
            if '---' in stripped:
                continue

            cols = [c.strip() for c in stripped.split('|')[1:-1]]
            html_content.append('<tr>')
            for col in cols:
                tag = 'th' if table_header else 'td'
                # parse bold/italic inside table cell
                col_html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', col)
                col_html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', col_html)
                # parse links
                col_html = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', col_html)
                html_content.append(f'<{tag}>{col_html}</{tag}>')
            html_content.append('</tr>')
            table_header = False
            continue
        else:
            if in_table:
                in_table = False
                html_content.append('</table></div>')

        # Handle empty line
        if not stripped:
            if in_list:
                in_list = False
                html_content.append('</ul>')
            continue

        # Handle Headings
        if stripped.startswith('# '):
            html_content.append(f'<h1>{stripped[2:]}</h1>')
        elif stripped.startswith('## '):
            html_content.append(f'<h2>{stripped[3:]}</h2>')
        elif stripped.startswith('### '):
            html_content.append(f'<h3>{stripped[4:]}</h3>')
        elif stripped.startswith('#### '):
            html_content.append(f'<h4>{stripped[5:]}</h4>')

        # Handle Bullet Lists
        elif stripped.startswith('- ') or stripped.startswith('* '):
            if not in_list:
                in_list = True
                html_content.append('<ul>')
            item_text = stripped[2:]
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', item_text)
            item_text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', item_text)
            item_text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', item_text)
            html_content.append(f'<li>{item_text}</li>')

        # Handle Blockquotes
        elif stripped.startswith('>'):
            html_content.append(f'<blockquote>{stripped[1:].strip()}</blockquote>')

        # Handle Normal Paragraphs
        else:
            para = stripped
            para = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', para)
            para = re.sub(r'\*(.*?)\*', r'<em>\1</em>', para)
            para = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', para)
            html_content.append(f'<p>{para}</p>')

    if in_list:
        html_content.append('</ul>')
    if in_table:
        html_content.append('</table></div>')

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: #333;
      max-width: 800px;
      margin: 40px auto;
      padding: 0 20px;
      background-color: #ffffff;
    }}
    h1 {{
      font-size: 2.2rem;
      border-bottom: 2px solid #0056b3;
      color: #0056b3;
      padding-bottom: 10px;
      margin-top: 40px;
    }}
    h2 {{
      font-size: 1.6rem;
      color: #333;
      border-bottom: 1px solid #ddd;
      padding-bottom: 8px;
      margin-top: 30px;
    }}
    h3 {{
      font-size: 1.2rem;
      color: #555;
      margin-top: 20px;
    }}
    p {{
      margin: 1em 0;
      text-align: justify;
    }}
    ul {{
      margin: 1em 0;
      padding-left: 20px;
    }}
    li {{
      margin-bottom: 6px;
    }}
    .table-container {{
      overflow-x: auto;
      margin: 20px 0;
    }}
    table {{
      border-collapse: collapse;
      width: 100%;
      background-color: #fff;
    }}
    th, td {{
      border: 1px solid #ddd;
      padding: 10px;
      text-align: left;
    }}
    th {{
      background-color: #0056b3;
      color: white;
      font-weight: bold;
    }}
    tr:nth-child(even) {{
      background-color: #f9f9f9;
    }}
    blockquote {{
      background: #f9f9f9;
      border-left: 5px solid #0056b3;
      margin: 1.5em 0;
      padding: 0.5em 15px;
      color: #555;
    }}
    pre {{
      background-color: #f4f4f4;
      border: 1px solid #ddd;
      border-radius: 4px;
      padding: 15px;
      overflow-x: auto;
      font-family: Menlo, Monaco, Consolas, "Courier New", monospace;
      font-size: 0.85rem;
    }}
    code {{
      font-family: Menlo, Monaco, Consolas, "Courier New", monospace;
      background-color: #f4f4f4;
      padding: 2px 4px;
      border-radius: 3px;
      font-size: 0.9em;
    }}
    pre code {{
      padding: 0;
      background-color: transparent;
      font-size: inherit;
    }}
    @media print {{
      body {{
        margin: 20mm;
      }}
      h1, h2, h3, tr {{
        page-break-inside: avoid;
      }}
    }}
  </style>
</head>
<body>
  {"".join(html_content)}
</body>
</html>
"""
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"Successfully converted {md_path} to {html_path}")

if __name__ == '__main__':
    md_to_html('/Users/abhisheksingh/ClaudeToken/ClaudeDemo/docs/PDD_UIBank_Loan_Application.md', '/Users/abhisheksingh/ClaudeToken/ClaudeDemo/docs/PDD_UIBank_Loan_Application.html', 'Process Definition Document (PDD)')
    md_to_html('/Users/abhisheksingh/ClaudeToken/ClaudeDemo/docs/SDD_UIBank_Loan_Application.md', '/Users/abhisheksingh/ClaudeToken/ClaudeDemo/docs/SDD_UIBank_Loan_Application.html', 'Solution Design Document (SDD)')
