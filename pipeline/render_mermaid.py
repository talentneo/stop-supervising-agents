"""Minimal mermaid flowchart -> SVG renderer for the book's simple diagrams.
Supports: flowchart TB|LR, nodes ID[label], ID["label"], ID{label}; edges A --> B, A -->|label| B,
A -->|"label"| B, A -- label --> B, A -.->|"label"| B (dashed). <br/> becomes a line break.
TB diagrams are wrapped into columns of at most MAXCOL layers so the figure stays page-friendly.
usage: python3 render_mermaid.py manuscript.md outdir  -> outdir/fig-01.svg ... (dry run; manuscript untouched)
"""
import re, sys, html, os

MAXCOL = 3
ROWCAP = 2
MARGIN = 22
COL_GAP, ROW_GAP = 90, 40
NODE_GAP = 28
FONT = 14

def text_w(s):
    return sum(14.5 if ord(ch) > 0x2E7F else 7.8 for ch in s)

def tokens(part):
    """CJK chars are individual tokens; runs of Latin letters/digits (with inner punctuation) stay together."""
    return re.findall(r"[A-Za-z0-9_@#./:<>'\-]+|.", part)

NO_LINE_START = "，。、；：）」』】》！？,.;:)]}"

def wrap(label, maxw=180):
    lines = []
    for part in label.split("<br/>"):
        cur = ""
        for tk in tokens(part):
            if text_w(cur + tk) > maxw and cur:
                lines.append(cur.rstrip()); cur = tk
            else:
                cur += tk
        lines.append(cur.rstrip())
    # never start a line with closing punctuation: pull the previous line's last token down
    for i in range(1, len(lines)):
        while lines[i] and lines[i][0] in NO_LINE_START and len(lines[i-1]) > 1:
            tk = tokens(lines[i-1])[-1]
            lines[i-1] = lines[i-1][:-len(tk)].rstrip()
            lines[i] = tk + lines[i]
    return [l for l in lines if l]

NODE = r'(?:\s*(\[|\{)([^\]\}|]*)(\]|\}))?'
def parse(block):
    lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
    direction = "TB"
    if lines and lines[0].lower().startswith("flowchart"):
        parts = lines[0].split()
        direction = parts[1].upper() if len(parts) > 1 else "TB"
        lines = lines[1:]
    nodes, edges = {}, []
    def setn(nid, shape, label):
        if shape is None:
            nodes.setdefault(nid, ("box", nid))
        else:
            nodes[nid] = ("diamond" if shape == "{" else "box", label.strip().strip('"'))
    for ln in lines:
        em = re.match(r'^([A-Za-z0-9_]+)' + NODE + r'\s*(-\.->|-->|--)\s*(.*)$', ln)
        if not em:
            nm = re.match(r'^([A-Za-z0-9_]+)' + NODE + r'$', ln)
            if nm:
                setn(nm.group(1), nm.group(2), nm.group(3))
            continue
        src = em.group(1); setn(src, em.group(2), em.group(3))
        arrow, rest = em.group(5), em.group(6)
        dashed = arrow == "-.->"
        lab = None
        lm = re.match(r'^\|([^\|]*)\|\s*(.*)$', rest)
        if lm:
            lab = lm.group(1).strip().strip('"'); rest = lm.group(2)
        if arrow == "--":
            lm2 = re.match(r'^(.*?)\s*-->\s*(.*)$', rest)
            lab = lm2.group(1).strip().strip('"'); rest = lm2.group(2)
        dm = re.match(r'^([A-Za-z0-9_]+)' + NODE + r'$', rest)
        dst = dm.group(1); setn(dst, dm.group(2), dm.group(3))
        edges.append((src, dst, lab, dashed))
    return direction, nodes, edges

def measure(nodes):
    sizes = {}
    for n, (shape, label) in nodes.items():
        ls = wrap(label)
        w = max(text_w(l) for l in ls) + (48 if shape == "diamond" else 28)
        h = 17 * len(ls) + (30 if shape == "diamond" else 18)
        sizes[n] = (max(w, 96 if shape == "box" else 120), max(h, 38), ls)
    return sizes

def levels(nodes, edges):
    """Longest-path levels on the DAG obtained by dropping back edges (edges into a node on the DFS stack)."""
    succ = {n: [] for n in nodes}
    for s_, d_, _, _ in edges:
        if s_ != d_:
            succ[s_].append(d_)
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in nodes}
    back = set()
    order = []
    def dfs(u):
        color[u] = GRAY
        for v in succ[u]:
            if color[v] == GRAY:
                back.add((u, v))
            elif color[v] == WHITE:
                dfs(v)
        color[u] = BLACK
        order.append(u)
    for n in nodes:
        if color[n] == WHITE:
            dfs(n)
    pred = {n: [] for n in nodes}
    for s_, d_, _, _ in edges:
        if s_ != d_ and (s_, d_) not in back:
            pred[d_].append(s_)
    level = {n: 0 for n in nodes}
    for n in reversed(order):  # reversed post-order = topological order
        ps = [level[p] for p in pred[n]]
        level[n] = (max(ps) + 1) if ps else 0
    return level

wide_flag = [False]

def layout(direction, nodes, edges, sizes):
    lv = levels(nodes, edges)
    by_level = {}
    for n in nodes: by_level.setdefault(lv[n], []).append(n)
    for L in by_level:  # stable order: order of first appearance
        by_level[L].sort(key=lambda n: list(nodes).index(n))
    pos = {}
    if direction == "LR":
        row_h = {L: max(sizes[n][1] for n in ns) for L, ns in by_level.items()}
        col_w = {L: max(sizes[n][0] for n in ns) for L, ns in by_level.items()}
        total_h = max(sum(sizes[n][1] for n in ns) + NODE_GAP * (len(ns) - 1) for ns in by_level.values())
        x = MARGIN
        for L in sorted(by_level):
            stack_h = sum(sizes[n][1] for n in by_level[L]) + NODE_GAP * (len(by_level[L]) - 1)
            y = MARGIN + (total_h - stack_h) / 2
            for n in by_level[L]:
                w, h, _ = sizes[n]
                pos[n] = (x + col_w[L] / 2, y + h / 2)
                y += h + NODE_GAP
            x += col_w[L] + COL_GAP
        W, H = x - COL_GAP + MARGIN, total_h + 2 * MARGIN
        return pos, W, H, lv, None

    # TB: wide layers (>=3 nodes) get at most ROWCAP nodes per row in a single column;
    # otherwise layers are wrapped into column groups of MAXCOL layers.
    rowcap = max(len(ns) for ns in by_level.values())
    wide = rowcap >= 3
    wide_flag[0] = wide
    groups = {}
    for L, ns in by_level.items():
        groups.setdefault(0 if wide else L // MAXCOL, {})[L] = ns
    x = MARGIN
    group_x = {}
    max_H = 0
    for g in sorted(groups):
        layers = groups[g]
        cap = ROWCAP if wide else 10**6
        col_w = max(sizes[n][0] for ns in layers.values() for n in ns) + NODE_GAP
        def subrows(ns):
            return [ns[i:i + cap] for i in range(0, len(ns), cap)]
        width = max(len(sr) for ns in layers.values() for sr in subrows(ns)) * col_w - NODE_GAP
        height = 0
        for L in sorted(layers):
            for sr in subrows(layers[L]):
                height += max(sizes[n][1] for n in sr) + ROW_GAP
        height -= ROW_GAP
        max_H = max(max_H, height)
        y = MARGIN
        for L in sorted(layers):
            for sr in subrows(layers[L]):
                row_w = len(sr) * col_w - NODE_GAP
                x0 = x + (width - row_w) / 2
                rh = max(sizes[n][1] for n in sr)
                for i, n in enumerate(sr):
                    w, h, _ = sizes[n]
                    pos[n] = (x0 + i * col_w + w / 2, y + rh / 2)
                y += rh + ROW_GAP
        group_x[g] = (x, width)
        x += width + COL_GAP
    W, H = x - COL_GAP + MARGIN, max_H + 2 * MARGIN
    return pos, W, H, lv, group_x

def esc(s): return html.escape(s, quote=False)

def render(block):
    direction, nodes, edges = parse(block)
    sizes = measure(nodes)
    pos, W, H, lv, group_x = layout(direction, nodes, edges, sizes)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" font-family="Noto Sans CJK SC, PingFang SC, Microsoft YaHei, sans-serif" font-size="{FONT}">',
           f'<rect width="{W:.0f}" height="{H:.0f}" fill="#ffffff"/>',
           '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#4a4a6a"/></marker></defs>']
    need_w = [W]
    need_left = [0.0]
    def label_at(x, y, lab):
        lw = text_w(lab) + 12
        need_w[0] = max(need_w[0], x + lw / 2 + 10)
        need_left[0] = max(need_left[0], (lw / 2 + 10) - x)
        out.append(f'<rect x="{x-lw/2:.0f}" y="{y-10:.0f}" width="{lw:.0f}" height="20" fill="#ffffff" fill-opacity="0.95"/>')
        out.append(f'<text x="{x:.0f}" y="{y+5:.0f}" text-anchor="middle" fill="#2b2b3d">{esc(lab)}</text>')
    for s, d, lab, dashed in edges:
        (sx, sy), (dx, dy) = pos[s], pos[d]
        sw, sh, _ = sizes[s]; dw, dh, _ = sizes[d]
        dash = ' stroke-dasharray="6 5"' if dashed else ''
        if direction == "LR":
            back = lv[d] <= lv[s]
            if not back:
                x1, y1, x2, y2 = sx + sw / 2, sy, dx - dw / 2, dy
                path = f"M {x1:.0f} {y1:.0f} C {(x1+x2)/2:.0f} {y1:.0f}, {(x1+x2)/2:.0f} {y2:.0f}, {x2:.0f} {y2:.0f}"
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            else:
                x1, x2 = sx + sw / 2, dx + dw / 2
                xr = max(x1, x2) + 46
                path = f"M {x1:.0f} {sy:.0f} C {xr:.0f} {sy:.0f}, {xr:.0f} {dy:.0f}, {x2:.0f} {dy:.0f}"
                mx, my = xr, (sy + dy) / 2
        else:
            gs, gd = (0, 0) if wide_flag[0] else (lv[s] // MAXCOL, lv[d] // MAXCOL)
            same = gs == gd
            back = lv[d] <= lv[s]
            if same and not back:
                y1, y2 = sy + sh / 2, dy - dh / 2
                path = f"M {sx:.0f} {y1:.0f} C {sx:.0f} {(y1+y2)/2:.0f}, {dx:.0f} {(y1+y2)/2:.0f}, {dx:.0f} {y2:.0f}"
                mx, my = (sx + dx) / 2, (y1 + y2) / 2
            elif same and back:
                x1, x2 = sx + sw / 2, dx + dw / 2
                xr = max(x1, x2) + 46
                if xr > W - MARGIN: xr = W - MARGIN
                path = f"M {x1:.0f} {sy:.0f} C {xr:.0f} {sy:.0f}, {xr:.0f} {dy:.0f}, {x2:.0f} {dy:.0f}"
                mx, my = xr, (sy + dy) / 2
            elif gd > gs:  # forward to the next column: right side of src -> left side of dst
                x1, x2 = sx + sw / 2, dx - dw / 2
                mx = (group_x[gs][0] + group_x[gs][1] + group_x[gd][0]) / 2
                path = f"M {x1:.0f} {sy:.0f} C {mx:.0f} {sy:.0f}, {mx:.0f} {dy:.0f}, {x2:.0f} {dy:.0f}"
                my = (sy + dy) / 2
            else:  # back to an earlier column: route along the far left
                x1, x2 = sx - sw / 2, dx - dw / 2
                xl = MARGIN / 2
                path = f"M {x1:.0f} {sy:.0f} C {xl:.0f} {sy:.0f}, {xl:.0f} {dy:.0f}, {x2:.0f} {dy:.0f}"
                mx, my = xl, (sy + dy) / 2
        out.append(f'<path d="{path}" fill="none" stroke="#4a4a6a" stroke-width="1.6"{dash} marker-end="url(#arr)"/>')
        if lab:
            label_at(mx, my, lab)
    for n, (shape, label) in nodes.items():
        cx, cy = pos[n]; w, h, ls = sizes[n]
        x, y = cx - w / 2, cy - h / 2
        if shape == "diamond":
            pts = f"{cx:.0f},{y:.0f} {x+w:.0f},{cy:.0f} {cx:.0f},{y+h:.0f} {x:.0f},{cy:.0f}"
            out.append(f'<polygon points="{pts}" fill="#fff7e6" stroke="#c58a1a" stroke-width="1.6"/>')
        else:
            out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="7" fill="#eef0fb" stroke="#3f4a8a" stroke-width="1.6"/>')
        total = 17 * len(ls); ty = cy - total / 2 + 13
        for i, l in enumerate(ls):
            out.append(f'<text x="{cx:.0f}" y="{ty + i*17:.0f}" text-anchor="middle" fill="#1f1f2e">{esc(l)}</text>')
    dx = need_left[0]
    W2 = need_w[0] + dx
    out[0] = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2:.0f}" height="{H:.0f}" viewBox="0 0 {W2:.0f} {H:.0f}" font-family="Noto Sans CJK SC, PingFang SC, Microsoft YaHei, sans-serif" font-size="{FONT}">'
    out[1] = f'<rect width="{W2:.0f}" height="{H:.0f}" fill="#ffffff"/>'
    if dx > 0:
        out.insert(3, f'<g transform="translate({dx:.0f},0)">')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)

if __name__ == "__main__":
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    t = open(src, encoding="utf-8").read()
    for i, b in enumerate(re.findall(r"```mermaid\n(.*?)```", t, re.S), 1):
        svg = render(b)
        p = os.path.join(outdir, f"fig-{i:02d}.svg")
        open(p, "w", encoding="utf-8").write(svg)
        print("wrote", p, len(svg), "bytes")
