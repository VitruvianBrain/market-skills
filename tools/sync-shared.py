"""Copy shared/*.md into every skills/*/SKILL.md between the shared markers.

Run from anywhere:
  python3 tools/sync-shared.py          write the shared blocks into the skills
  python3 tools/sync-shared.py --check  change nothing; exit 1 if a skill is out of date
"""
import pathlib, re, sys

args = sys.argv[1:]
if args not in ([], ["--check"]):
    sys.exit(__doc__)
check = args == ["--check"]
root = pathlib.Path(__file__).resolve().parent.parent
blocks = {n: (root / "shared" / f"{n}.md").read_text().strip() for n in ("standard-rules", "self-check")}
stale = []
for f in sorted(root.glob("skills/*/SKILL.md")):
    old = t = f.read_text()
    for n, body in blocks.items():
        pat = re.compile(rf"<!-- shared:{n} start -->.*?<!-- shared:{n} end -->", re.S)
        if not pat.search(t):
            sys.exit(f"{f}: missing markers for {n}")
        t = pat.sub(lambda m: f"<!-- shared:{n} start -->\n{body}\n<!-- shared:{n} end -->", t)
    if t != old:
        stale.append(f.relative_to(root))
        if not check:
            f.write_text(t)
for s in stale:
    print(("out of date: " if check else "synced: ") + str(s))
sys.exit(1 if check and stale else 0)
