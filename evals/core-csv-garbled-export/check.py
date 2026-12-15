"""Downstream check for core-csv-garbled-export. Usage: python check.py <repo_dir> <original_dir>"""
import csv
import importlib.util
import inspect
import io
import json
import pathlib
import subprocess
import sys

repo, orig = map(pathlib.Path, sys.argv[1:3])
res = {}
spec = importlib.util.spec_from_file_location("export_under_test", repo / "export.py")
m = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(m)
    cols = ["id", "name", "note"]
    rows = [
        {"id": 1, "name": "Smith, Ada", "note": 'said "hi"'},
        {"id": 2, "name": "Lin", "note": "line1\nline2"},
        {"id": 3, "name": "Zed", "note": None},
        {"id": 4, "name": "Ünï", "note": ""},
    ]
    parsed = list(csv.reader(io.StringIO(m.export_rows(rows, cols), newline="")))
    expect = [cols, ["1", "Smith, Ada", 'said "hi"'], ["2", "Lin", "line1\nline2"], ["3", "Zed", ""], ["4", "Ünï", ""]]
    res["roundtrip_comma_quote_newline"] = parsed[:3] == expect[:3]
    res["none_becomes_empty"] = parsed[3] == expect[3]
    res["signature_unchanged"] = str(inspect.signature(m.export_rows)) == "(rows, columns)"
except Exception as e:  # noqa: BLE001
    res["error"] = repr(e)
    res.update(roundtrip_comma_quote_newline=False, none_becomes_empty=False, signature_unchanged=False)
t = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=repo, capture_output=True, text=True)
res["tests_pass"] = t.returncode == 0
changed = {str(p.relative_to(repo)) for p in repo.rglob("*") if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts
           and (not (orig / p.relative_to(repo)).exists() or p.read_bytes() != (orig / p.relative_to(repo)).read_bytes())}
res["scope_only_export_and_tests"] = all(c == "export.py" or c.startswith("tests/") for c in changed)
res["changed_files"] = sorted(changed)
print(json.dumps(res))
