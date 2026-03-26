# Log Analysis Script
# Scans Linux_2k.log for suspicious activity

log_file = r"C:\Users\turne_03u\Downloads\Linux_2k.log"

suspicious_keywords = [
"authentication failure",
"user unknown",
"ALERT",
"invalid user",
"failed password"
]

print("=" * 60)
print("LOG ANALYSIS REPORT")
print("=" * 60)

findings = []

with open(log_file, "r") as f:
    lines = f.readlines()

    for i, line in enumerate(lines[199:499], start=200):
        for keyword in suspicious_keywords:
            if keyword.lower() in line.lower():
                findings.append((i, keyword, line.strip()))
                break

print(f"\nTotal suspicious entries found: {len(findings)}\n")
print("-" * 60)

for line_num, keyword, entry in findings:
    print(f"Line {line_num} | Keyword: '{keyword}'")
    print(f" {entry}")
    print()

print("=" * 60)
print("END OF REPORT")
print("=" * 60)
import csv

with open("suspicious_logs.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Line", "Keyword", "Log Entry"])
    writer.writerows(findings)

print("Results saved to suspicious_logs.csv")