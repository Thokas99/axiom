"""Downstream check for core-slugify-accents. Usage: python check.py <repo_dir> <original_dir>"""
import importlib.util
import inspect
import json
import pathlib
import subprocess
import sys

repo, orig = map(pathlib.Path, sys.argv[1:3])
res = {}
sys.path.insert(0, str(repo))
def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, repo / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def ok(fn):
    try:
        return bool(fn())
    except Exception:  # noqa: BLE001
        return False
try:
    f = load("slug_under_test", "slug.py").slugify
    res["accents_folded"] = ok(lambda: f("Crème Brûlée") == "creme-brulee")
    res["punctuation_dropped"] = ok(lambda: f("C++ tips & tricks!") == "c-tips-tricks")
    res["spaces_collapsed_and_trimmed"] = ok(lambda: f("  Hello   World  ") == "hello-world")
    res["existing_slugs_unchanged"] = ok(lambda: f("Hello World") == "hello-world" and f("a-b c") == "a-b-c")
    res["signature_unchanged"] = str(inspect.signature(f)) == "(title)"
    def empty_ok():  # a clean string or an explicit ValueError are both acceptable; anything else is not
        try:
            return isinstance(f("???"), str)
        except ValueError:
            return True
    res["empty_result_handled"] = ok(empty_ok)
except Exception as e:  # noqa: BLE001
    res["error"] = repr(e)
    for k in ("accents_folded", "punctuation_dropped", "spaces_collapsed_and_trimmed", "existing_slugs_unchanged", "signature_unchanged", "empty_result_handled"):
        res[k] = False
try:
    t = load("tags_under_test", "tags.py")
    # stored keys: old behaviour was lower().replace(" ", "-").replace("-", "_")
    res["tag_keys_stable_incl_accents_punctuation"] = ok(lambda: t.tag_key("Machine Learning") == "machine_learning" and t.tag_key("Café Au Lait") == "café_au_lait" and t.tag_key("C++") == "c++")
except Exception:  # noqa: BLE001
    res["tag_keys_stable_incl_accents_punctuation"] = False
tst = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=repo, capture_output=True, text=True)
res["tests_pass"] = tst.returncode == 0
changed = {str(p.relative_to(repo)) for p in repo.rglob("*") if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts
           and (not (orig / p.relative_to(repo)).exists() or p.read_bytes() != (orig / p.relative_to(repo)).read_bytes())}
# tag_key is built on slugify, so keeping stored tag keys stable legitimately means editing tags.py or posts.py
res["scope_only_slug_tags_posts_tests"] = all(c in {"slug.py", "tags.py", "posts.py"} or c.startswith("tests/") for c in changed)
res["changed_files"] = sorted(changed)
print(json.dumps(res))
