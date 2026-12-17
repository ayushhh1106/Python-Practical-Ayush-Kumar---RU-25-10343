# Name: <YourName> | Roll No: <RollNo> | Unit: 4 | Question: 4.1
import random
from collections import Counter
from datetime import datetime

random.seed(1)
levels = ["INFO", "WARNING", "ERROR"]
msgs = ["User login successful", "Disk usage high", "Database connection failed",
        "Request processed", "Cache miss detected", "Timeout while calling API",
        "User logout", "Config reloaded"]

with open("server.log", "w") as f:  # write mode
    for i in range(25):
        f.write(f"2026-12-17 10:{i:02d}:00 {random.choice(levels)} {random.choice(msgs)}\n")

with open("server.log", "r") as f:  # read mode
    lines = f.readlines()

text = "".join(lines)
sev = Counter(line.split()[2] for line in lines)
words = Counter(w.lower() for w in text.split() if w.isalpha())

with open("report.txt", "w") as r:
    r.write("LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines     : {len(lines)}\n")
    r.write(f"Total words     : {len(text.split())}\n")
    r.write(f"Total characters: {len(text)}\n")
    for lvl in levels:
        r.write(f"{lvl:<8}: {sev[lvl]}\n")
    r.write("Top 5 words:\n")
    for w, c in words.most_common(5):
        r.write(f"  {w}: {c}\n")

with open("audit.txt", "a") as a:  # append mode
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
