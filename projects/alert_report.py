from collections import Counter

log_file = "/data/data/com.termux/files/home/cybersec-portfolio/alert_log.txt"

try:
    with open(log_file, "r") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("Log file not found.")
    exit()

# Extract date from each log line (assuming date is the first word)
dates = [line.split(" ")[0] for line in lines]
counts = Counter(dates)

print("Alert summary by date:")
for date, count in sorted(counts.items()):
    print(f"{date}: {count} alerts sent")
