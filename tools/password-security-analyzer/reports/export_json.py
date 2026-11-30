import json
from pathlib import Path
from security.privacy import redact

def export_json(report, path):
    Path(path).write_text(json.dumps(redact(report), indent=2, ensure_ascii=False), encoding="utf-8")
