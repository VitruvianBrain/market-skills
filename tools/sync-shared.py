"""Copy shared/*.md into every skills/*/SKILL.md between the shared markers.
Run from the repo root:  python3 tools/sync-shared.py"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
blocks = {n: (root / "shared" / f"{n}.md").read_text().strip() for n in ("standard-rules", "self-check")}
for f in sorted(root.glob("skills/*/SKILL.md")):
    t = f.read_text()
    for n, body in blocks.items():
        pat = re.compile(rf"<!-- shared:{n} start -->.*?<!-- shared:{n} end -->", re.S)
        new = f"<!-- shared:{n} start -->\n{body}\n<!-- shared:{n} end -->"
        if not pat.search(t):
            raise SystemExit(f"{f}: missing markers for {n}")
        t = pat.sub(lambda m: new, t)
    f.write_text(t)
    print("synced", f.relative_to(root))
