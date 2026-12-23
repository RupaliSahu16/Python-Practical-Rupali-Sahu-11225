import datetime
from collections import Counter

logs = [
    "2026-12-20 09:00 INFO Server started",
    "2026-12-20 09:05 INFO User logged in",
    "2026-12-20 09:10 WARNING Low memory",
    "2026-12-20 09:15 ERROR Database failed",
    "2026-12-20 09:20 INFO File uploaded",
    "2026-12-20 09:25 INFO User logged out",
    "2026-12-20 09:30 WARNING Slow response",
    "2026-12-20 09:35 ERROR Connection failed",
    "2026-12-20 09:40 INFO Server running",
    "2026-12-20 09:45 INFO Backup completed",
    "2026-12-20 10:00 WARNING High CPU usage",
    "2026-12-20 10:05 INFO User logged in",
    "2026-12-20 10:10 ERROR File not found",
    "2026-12-20 10:15 INFO Data saved",
    "2026-12-20 10:20 INFO Server running",
    "2026-12-20 10:25 WARNING Low storage",
    "2026-12-20 10:30 INFO Backup completed",
    "2026-12-20 10:35 ERROR Access denied",
    "2026-12-20 10:40 INFO User logged out",
    "2026-12-20 10:45 INFO Server stopped"
]

with open("server.log", "w") as f:
    for line in logs:
        f.write(line + "\n")

with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()

info = 0
warning = 0
error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

word_count = Counter(words)
top_words = word_count.most_common(5)

report = f"""
===== SERVER LOG REPORT =====

Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(data)}

INFO Messages: {info}
WARNING Messages: {warning}
ERROR Messages: {error}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

print(report)

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write("Report generated at: " + str(datetime.datetime.now()) + "\n")

print("Log analysis completed! Your server report is ready.")
