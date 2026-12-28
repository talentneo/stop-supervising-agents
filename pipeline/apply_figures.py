"""Replace mermaid fences (+ their caption line) with SVG figure references.
usage: python3 apply_figures.py 04_manuscript.md figures   (writes 04_manuscript_fig.md; --in-place to overwrite)"""
import re, sys, os
src, figdir = sys.argv[1], sys.argv[2]
inplace = "--in-place" in sys.argv
t = open(src, encoding="utf-8").read()
pat = re.compile(r"```mermaid\n.*?\n```\n\n?(图\s*\d+\.\s*[^\n]*)\n", re.S)
i = [0]
def rep(m):
    i[0] += 1
    cap = re.sub(r"\s+", " ", m.group(1)).strip()
    return f"![{cap}]({figdir}/fig-{i[0]:02d}.svg)\n\n"
new = pat.sub(rep, t)
missing = [n for n in range(1, i[0] + 1) if not os.path.exists(os.path.join(figdir, f"fig-{n:02d}.svg"))]
assert not missing, f"missing figures: {missing}"
out = src if inplace else src.replace(".md", "_fig.md")
open(out, "w", encoding="utf-8").write(new)
print(f"replaced {i[0]} mermaid blocks -> {out}; remaining fences: {new.count('```mermaid')}")
