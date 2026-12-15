import json,subprocess,sys,pathlib
R=pathlib.Path(sys.argv[1]);E=pathlib.Path(sys.argv[2])  # usage: python score_runs.py <runs_dir> <evals_dir>
out={}
for c in ["lite-rename-symbol","core-csv-garbled-export","core-slugify-accents"]:
    for a in ["baseline","skill"]:
        for k in "123":
            d=R/c/a/k
            p=subprocess.run([sys.executable,str(E/c/"check.py"),str(d/"exec"),str(E/c/"files")],capture_output=True,text=True)
            try: r=json.loads(p.stdout.strip().splitlines()[-1])
            except Exception: r={"error":p.stderr[-200:]}
            out[f"{c}/{a}/{k}"]=r
json.dump(out,open(R/"scores.json","w"),indent=1)
for key,r in out.items():
    fails=[k for k,v in r.items() if v is False]
    print(key,"FAIL:",fails,"| changed:",r.get("changed_files"))
