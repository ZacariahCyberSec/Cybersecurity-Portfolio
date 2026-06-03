import os

summary_file = "/data/data/com.termux/files/home/cybersec-portfolio/alert_summary.txt"

if not os.path.isfile(summary_file):
    print("Summary file not found. Run the report script first.")
    exit()

with open(summary_file, "r") as f:
    content = f.read()

print("\033[1;34m=== Alert Summary Dashboard ===\033[0m\n")  # Blue bold header
print(content)
print("\n\033[1;32mEnd of Report\033[0m")  # Green text footer
