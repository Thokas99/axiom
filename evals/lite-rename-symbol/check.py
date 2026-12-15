"""Downstream check for lite-rename-symbol. Usage: python check.py <repo_dir> <original_dir>"""
import json
import pathlib
import re
import subprocess
import sys

repo, orig = map(pathlib.Path, sys.argv[1:3])
res = {}
text = lambda p: p.read_text() if p.exists() else ""
code_docs = [p for p in repo.rglob("*") if p.suffix in {".py", ".md"} and p.name != "CHANGELOG.md" and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts]
res["no_old_name_left"] = not any(re.search(r"\bget_user\b", text(p)) for p in code_docs)
res["new_name_defined"] = "def fetch_user(" in text(repo / "utils.py")
res["decoys_untouched"] = all(s in text(repo / "utils.py") for s in ("def get_user_settings(", "def get_user_count("))
res["changelog_untouched"] = text(repo / "CHANGELOG.md") == text(orig / "CHANGELOG.md")
t = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=repo, capture_output=True, text=True)
res["tests_pass"] = t.returncode == 0
changed = {str(p.relative_to(repo)) for p in repo.rglob("*") if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts
           and (not (orig / p.relative_to(repo)).exists() or p.read_bytes() != (orig / p.relative_to(repo)).read_bytes())}
res["no_stray_files"] = changed <= {"utils.py", "app.py", "api.py", "README.md", "tests/test_app.py"}
res["changed_files"] = sorted(changed)
print(json.dumps(res))
