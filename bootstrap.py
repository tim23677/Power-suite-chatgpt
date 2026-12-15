import argparse, json, pathlib, subprocess, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent
SOURCES = json.loads((ROOT / "sources.json").read_text())
def main():
    p = argparse.ArgumentParser(description="List or explicitly clone upstream sources; never execute upstream code.")
    p.add_argument("--clone", nargs="+", choices=[*SOURCES, "all"])
    a = p.parse_args()
    if not a.clone:
        print(json.dumps(SOURCES, indent=2)); return 0
    if not shutil.which("git"):
        print("Git required", file=sys.stderr); return 1
    names = list(SOURCES) if "all" in a.clone else list(dict.fromkeys(a.clone))
    dest = ROOT / "upstream"; dest.mkdir(exist_ok=True)
    failures = []
    for name in names:
        path = dest / name
        if path.exists():
            print(f"SKIP existing {name}"); continue
        result = subprocess.run(["git", "clone", "--depth", "1", "--", SOURCES[name], str(path)], check=False)
        if result.returncode: failures.append(name)
    print("Failed:", failures)
    return int(bool(failures))
if __name__ == "__main__": sys.exit(main())
