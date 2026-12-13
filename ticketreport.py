import csv
from collections import Counter
import os

csv_file = "tickets.csv"
report_file = "angarishebi_report.txt"

if not os.path.exists(csv_file):
    sample_tickets = [
        ["id", "title", "category", "status"],
        ["TCK-101", "Wi-Fi ar mushaobs meore sartulze", "Network", "Open"],
        ["TCK-102", "laptopi ar irtveba", "Hardware", "In Progress"],
        ["TCK-103", "Email parolebis reseti", "Account", "Closed"],
        ["TCK-104", "Printeri ar bechdavs", "Hardware", "Open"],
        ["TCK-105", "VPN kavshiris shecdoma", "Network", "Closed"],
    ]
    with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(sample_tickets)

tickets = []
with open(csv_file, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        tickets.append(row)

total_count = len(tickets)
status_counts = Counter(t["status"] for t in tickets)
category_counts = Counter(t["category"] for t in tickets)

report_lines = [
    "=== IT GANACKHADEBIS MOKLE ANGARISHI ==="
    f"Sul ganackhadebis raodenoba: {total_count}",
    "",
    "satusis mixedvit:"
]

for status, count in status_counts.items():
    report_lines.append(f"  - {status}: {count}")

report_lines.append("")
report_lines.append("Kategoriis mixedvit:")
for category, count in category_counts.items():
    report_lines.append(f"  - {category}: {count}")

report_text = "\n".join(report_lines)

print(report_text)

with open(report_file, mode="w", encoding="utf-8") as f:
    f.write(report_text)

print(f"\nAngarishi shenaxulia failshi: {report_file}")

input("Gasasvlelad daawiret Enter-s...")
