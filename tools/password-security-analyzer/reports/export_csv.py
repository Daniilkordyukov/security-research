import csv
from pathlib import Path

def export_csv(report, path):
    a = report["analysis"]
    with Path(path).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["metric", "value"])
        writer.writerow(["score", a["score"]])
        writer.writerow(["level", a["level"]])
        writer.writerow(["length", a["length"]])
        writer.writerow(["theoretical_entropy_bits", a["theoretical_entropy_bits"]])
        for i, item in enumerate(a["findings"], 1):
            writer.writerow([f"finding_{i}", f"{item['level']}: {item['message']}"])
