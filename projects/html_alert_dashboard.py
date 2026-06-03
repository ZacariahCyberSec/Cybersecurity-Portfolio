import os
from datetime import datetime

summary_file = "/data/data/com.termux/files/home/cybersec-portfolio/alert_summary.txt"
html_file = "/data/data/com.termux/files/home/cybersec-portfolio/alert_dashboard.html"

def colorize_line(line):
    if "CRITICAL" in line or "ERROR" in line:
        return f'<span style="color: red; font-weight: bold;">{line}</span>'
    elif "WARNING" in line:
        return f'<span style="color: orange;">{line}</span>'
    elif "INFO" in line:
        return f'<span style="color: green;">{line}</span>'
    else:
        return line

if not os.path.isfile(summary_file):
    html_content = "<h2>No alert summary found. Run the report script first.</h2>"
else:
    with open(summary_file, "r") as f:
        lines = f.readlines()
    colored_lines = [colorize_line(line.strip()) for line in lines]
    summary_html = "<br>".join(colored_lines)

    html_content = f"""
    <html>
    <head>
      <title>Alert Summary Dashboard</title>
      <style>
        body {{ font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; }}
        h1 {{ color: #2c3e50; }}
        .footer {{ margin-top: 20px; font-size: small; color: #555; }}
      </style>
    </head>
    <body>
      <h1>Alert Summary Dashboard</h1>
      <div>{summary_html}</div>
      <div class="footer">Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</div>
    </body>
    </html>
    """

with open(html_file, "w") as f:
    f.write(html_content)

print(f"HTML dashboard with color coding generated at {html_file}")
