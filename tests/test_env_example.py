"""各サービスの .env.example のキー集合が、コードの読む環境変数名と一致することを確かめる。

キー一覧をテストに書かず、コードから拾った名前と .env.example のキーを比べる。
"""

import pytest
from env_names import ROOT, SERVICE_DIRS, names_read_by_code


def _keys_in_env_example(service_dir: str) -> set[str]:
    keys: set[str] = set()
    for line in (ROOT / service_dir / ".env.example").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        # 区分見出しのコメントと空行は値を持たないので無視する。
        if not line or line.startswith("#"):
            continue
        keys.add(line.split("=", 1)[0].strip())
    return keys


@pytest.mark.parametrize("service_dir", SERVICE_DIRS)
def test_env_exampleのキー集合がコードの読む環境変数名と一致する(service_dir):
    assert _keys_in_env_example(service_dir) == names_read_by_code(service_dir)
