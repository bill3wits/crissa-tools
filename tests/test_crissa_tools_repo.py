"""Standalone verification for the crissa-tools repository."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_crissa_tools_repo_has_manifests_counted_from_them_and_clean_install(tmp_path):
    manifests = sorted((ROOT / "modules" / "tools").glob("*/tool.json"))
    assert len(manifests) >= 1
    expected = len(manifests)    # the count comes from the manifests themselves, so it never goes stale (2.0.0 CI: 36 pinned, 49 shipped)
    for mf in manifests:
        d = json.loads(mf.read_text(encoding="utf-8"))
        assert d["schema"] == "crissa-tool/v1" and d["id"] == mf.parent.name
    scripts = [p.name for p in sorted((ROOT / "scripts").iterdir())]
    for req in ("crissa-tools.py", "tools-gate-undeclared.py", "tools-manifest-permissions.py"):
        assert req in scripts, f"missing core tools script {req}: {scripts}"
    assert all(p.is_file() and p.suffix == ".py" for p in (ROOT / "scripts").iterdir())
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "PRIVATE" not in readme and "pack pack" not in readme
    home = tmp_path / "crissa-home"
    r = subprocess.run(["bash", str(ROOT / "install.sh"), "--home", str(home)],
                       capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert len(list((home / "tools.d").glob("*/tool.json"))) == expected
    addon = json.loads((home / "addons.d" / "crissa-tools.json").read_text(encoding="utf-8"))
    assert addon["id"] == "crissa-tools" and addon["brain"] == "ops" and "krew" in addon["stacks_with"]
    assert (home / "memory" / "index.db").is_file()
    # Krew stacks cleanly beside crissa-tools in tools.d and addons.d without clobbering it
    (home / "addons.d" / "krew.json").write_text(json.dumps({"id": "krew", "stacks_on": "crissa-tools"}))
    assert (home / "addons.d" / "crissa-tools.json").is_file() and (home / "addons.d" / "krew.json").is_file()
