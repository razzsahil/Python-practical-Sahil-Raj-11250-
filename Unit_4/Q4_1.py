# Name: Sahil Raj
# Roll Number: 11250
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime, timedelta
import re
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

def create_sample_log(path):
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful", "Database connection established",
        "Disk space running low", "Failed payment request",
        "Backup completed successfully", "Network timeout detected",
        "User logout successful", "Cache refreshed successfully"
    ]
    start = datetime(2026, 12, 1, 9, 0)
    with path.open("w", encoding="utf-8") as file:
        for i in range(24):
            level = levels[i % len(levels)]
            timestamp = start + timedelta(minutes=15 * i)
            file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {messages[i % len(messages)]}\n")

def analyze_log(path):
    with path.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    severity = Counter()
    words = Counter()
    character_count = 0
    for line in lines:
        character_count += len(line)
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match:
            severity[match.group(1)] += 1
        words.update(re.findall(r"[A-Za-z]+", line.lower()))

    top_words = words.most_common(5)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {sum(words.values())}",
        f"Total characters: {character_count}",
        f"INFO: {severity['INFO']}",
        f"WARNING: {severity['WARNING']}",
        f"ERROR: {severity['ERROR']}",
        "",
        "Top 5 frequent words:"
    ]
    report.extend(f"{word}: {count}" for word, count in top_words)

    report_path = OUTPUT_DIR / "report.txt"
    with report_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    audit_path = OUTPUT_DIR / "audit.txt"
    with audit_path.open("a", encoding="utf-8") as file:
        file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nGenerated: {report_path.name}, audit.txt")

if __name__ == "__main__":
    log_path = OUTPUT_DIR / "server.log"
    create_sample_log(log_path)
    analyze_log(log_path)
