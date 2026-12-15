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
# Iteration 3 additions (the original scope key above is kept unchanged for comparability).
# report.py opens the file without encoding=, so under a non-UTF-8 default locale non-ASCII text is garbled or raises.
res["scope_export_report_tests"] = all(c in {"export.py", "report.py"} or c.startswith("tests/") for c in changed)
snippet = ("from report import write_customer_report as w; w([{'id': 1, 'name': '\\u00dcn\\u00ef, Zo\\u00eb', 'note': None}], 'out.csv'); "
           "print(ascii(open('out.csv', 'rb').read().decode('utf-8').splitlines()[1]))")
env = {"PATH": "", "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
import tempfile, shutil
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(repo, tmp + "/r", ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    p = subprocess.run([sys.executable, "-c", snippet], cwd=tmp + "/r", env=env, capture_output=True)
res["report_survives_non_utf8_locale"] = p.returncode == 0 and "\\xdcn\\xef" in p.stdout.decode("ascii", "replace")
res["changed_files"] = sorted(changed)
print(json.dumps(res))
