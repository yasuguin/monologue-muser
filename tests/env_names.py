"""各サービスのコードが読む環境変数名を拾う。

.env.example と cloudbuild.yaml の両方の照合テストが同じ拾い方を使うよう、ここに 1 つだけ置く。
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVICE_DIRS = ("monologue-uploader", "monologue-summarizer", "monologue-notifier")

# os.environ.get("X") / os.environ["X"] と、summarizer の必須変数ヘルパー _required("X") を拾う。
_READ_PATTERNS = [
    re.compile(r"""os\.environ\.get\(\s*["']([A-Z][A-Z0-9_]*)["']"""),
    re.compile(r"""os\.environ\[\s*["']([A-Z][A-Z0-9_]*)["']\s*\]"""),
    re.compile(r"""_required\(\s*["']([A-Z][A-Z0-9_]*)["']"""),
]


def names_read_by_code(service_dir: str) -> set[str]:
    """サービス直下の .py（tests/ と conftest.py を除く）が読む環境変数名。"""
    names: set[str] = set()
    for path in (ROOT / service_dir).glob("*.py"):
        if path.name == "conftest.py":
            continue
        source = path.read_text(encoding="utf-8")
        for pattern in _READ_PATTERNS:
            names.update(pattern.findall(source))
    return names
