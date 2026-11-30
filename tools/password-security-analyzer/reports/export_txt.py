from pathlib import Path

def export_txt(report, path):
    a = report["analysis"]
    lines = [
        report["application"], f"Created: {report['created_utc']}",
        f"Score: {a['score']}/100", f"Level: {a['level']}",
        f"Length: {a['length']}", f"Theoretical entropy: {a['theoretical_entropy_bits']} bits",
        "", "Findings:"
    ]
    lines.extend(f"- [{x['level']}] {x['message']}" for x in a["findings"])
    lines.extend(["", "Recommendations:"])
    lines.extend(f"- {x}" for x in a["recommendations"])
    lines.extend(["", report["privacy"], report["note"]])
    Path(path).write_text("\\n".join(lines), encoding="utf-8")
