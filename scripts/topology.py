#!/usr/bin/env python3
"""Draw the netops-intent-lab topology: the site's signature line drawing.

    python3 scripts/topology.py           print both SVGs (wide and tall)
    python3 scripts/topology.py --write   replace them in index.html, between
                                          <!-- topology:start --> and <!-- topology:end -->,
                                          the hero background between <!-- hero-mesh:start/end -->,
                                          and refresh the page's topology-data copy of topology.json

Nodes, links and their 0-1 positions come from topology.json (the single source for this
drawing and the hero). They are the lab's real ones (github.com/Oussema-Neffati/netops-intent-lab):
2 ISPs, and per site 2 edge routers (iBGP), 2 core routers (VRRP), OSPF between them,
1 access switch and 2 hosts: 16 nodes. Colours come from the page's CSS (currentColor).
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent / "topology.json").read_text(encoding="utf-8"))
# Links as in intent/network.yml of netops-intent-lab, with the lab's link IDs.
# There is no core-to-core link: VRRP runs over the trunks through the access switch.
LINKS = [(l["a"], l["b"], l["id"]) for l in DATA["links"]]

def positions(W, H, tall=False):
    """Node positions in px for a W x H drawing, from the 0-1 coordinates in topology.json."""
    return {n["id"]: (round((n["tall"] if tall else n)["x"] * W), round((n["tall"] if tall else n)["y"] * H)) for n in DATA["nodes"]}

KIND = {n["id"]: n["kind"] for n in DATA["nodes"]}
def kind(n):
    k = KIND[n]
    return "rtr" if k in ("edge", "core") else k

def wide():
    W, H = 1200, 380
    pos = positions(W, H)
    lab = {"ISP1": (pos["ISP1"][0], pos["ISP1"][1] - 32, "middle"), "ISP2": (pos["ISP2"][0], pos["ISP2"][1] + 46, "middle")}
    for s, mir in (("A", False), ("B", True)):
        for k in ("E1", "C1"):
            x, y = pos[f"{s}-{k}"]; lab[f"{s}-{k}"] = (x, y - 32, "middle")
        for k in ("E2", "C2"):
            x, y = pos[f"{s}-{k}"]; lab[f"{s}-{k}"] = (x, y + 46, "middle")
        x, y = pos[f"{s}-SW"]; lab[f"{s}-SW"] = (x, y - 26, "middle")
        for h in ("1", "2"):
            n = f"h-{s.lower()}{h}"; x, y = pos[n]; lab[n] = (x, y + 38, "middle")
    proto = []
    for s, mir in (("A", False), ("B", True)):
        f = (lambda x: W - x) if mir else (lambda x: x)
        side_out = "start" if not mir else "end"
        proto += [(f(443), 201, "iBGP", "end" if not mir else "start", "acc"),
                  (f(305), 201, "VRRP", "middle", "p"),
                  (f(380), 258, "OSPF", "middle", "p"),
                  (f(175), 232, "VLANs", "middle", "p")]
    areas = [(18, 34, 506, 330, "Site A, AS 65001", 38, 60, "start"),
             (W - 18 - 506, 34, 506, 330, "Site B, AS 65002", W - 38, 60, "end"),
             (262, 70, 236, 252, None), (W - 262 - 236, 70, 236, 252, None)]
    return W, H, pos, lab, proto, areas, 17, 16

def tall():
    W, H = 340, 720
    pos = positions(W, H, tall=True)
    lab = {"ISP1": (pos["ISP1"][0] - 34, pos["ISP1"][1] + 5, "end"), "ISP2": (pos["ISP2"][0] + 34, pos["ISP2"][1] + 5, "start")}
    for s, mir in (("A", False), ("B", True)):
        for k in ("E1", "C1"):
            x, y = pos[f"{s}-{k}"]; lab[f"{s}-{k}"] = (x - 34, y + 5, "end")
        for k in ("E2", "C2"):
            x, y = pos[f"{s}-{k}"]; lab[f"{s}-{k}"] = (x + 34, y + 5, "start")
        x, y = pos[f"{s}-SW"]; lab[f"{s}-SW"] = (x - 34, y + 5, "end")
        x, y = pos[f"h-{s.lower()}1"]; lab[f"h-{s.lower()}1"] = (x - 24, y + 5, "end")
        x, y = pos[f"h-{s.lower()}2"]; lab[f"h-{s.lower()}2"] = (x + 24, y + 5, "start")
    proto = []
    for s, mir in (("A", False), ("B", True)):
        f = (lambda y: H - y) if mir else (lambda y: y)
        proto += [(170, f(270) if not mir else f(270) + 10, "iBGP", "middle", "acc"),
                  (170, f(208) if not mir else f(208) + 10, "VRRP", "middle", "p"),
                  (170, f(166) if not mir else f(166) + 10, "OSPF", "middle", "p"),
                  (204, f(123) if not mir else f(123) + 10, "VLANs", "start", "p")]
    areas = [(4, 4, 332, 318, "Site A, AS 65001", 14, 24, "start"),
             (4, H - 4 - 318, 332, 318, "Site B, AS 65002", 14, H - 12, "start"),
             (62, 150, 216, 160, None), (62, H - 150 - 160, 216, 160, None)]
    return W, H, pos, lab, proto, areas, 14, 13

ROUTER_ICON = "M{a} {b}h14M{c} {d}l3 3-3 3M{e} {g}h-14M{h} {i}l-3 3 3 3"

def svg(layout, cls, label):
    W, H, pos, lab, proto, areas, fs, ps = layout()
    o = [f'<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">',
         f'<g font-family="Hanken Grotesk,Hanken Fallback,Arial,sans-serif" font-size="{fs}">']
    for a in areas:
        x, y, w, h = a[:4]
        if a[4]:
            o.append(f'<rect class="area" x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/>')
        else:
            o.append(f'<rect class="ospf" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>')
    o.append('<g class="links">')
    for l in LINKS:
        (x1, y1), (x2, y2) = pos[l[0]], pos[l[1]]
        c = ' class="ibgp"' if l[2].endswith("5") and l[2][0] in "AB" else ""
        o.append(f'<line{c} data-link="{l[2]}" data-a="{l[0]}" data-b="{l[1]}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" pathLength="1"/>')
    o.append('</g><g class="nodes">')
    for n, (x, y) in pos.items():
        k = kind(n)
        if k in ("rtr", "isp"):
            r = 20 if k == "rtr" else 22
            extra = f'<circle cx="{x}" cy="{y}" r="{r+6}" class="ring"/>' if k == "isp" else ""
            o.append(extra + f'<circle cx="{x}" cy="{y}" r="{r}"/>'
                     f'<path class="ico" d="M{x-8} {y-4}h16M{x+5} {y-8}l3 4-3 4M{x+8} {y+4}h-16M{x-5} {y}l-3 4 3 4"/>')
        elif k == "sw":
            o.append(f'<rect x="{x-26}" y="{y-14}" width="52" height="28" rx="5"/>'
                     f'<path class="ico" d="M{x-15} {y-4}h30M{x+15} {y+5}h-30"/>')
        else:
            o.append(f'<rect x="{x-15}" y="{y-11}" width="30" height="20" rx="3"/>'
                     f'<path class="ico" d="M{x-8} {y+14}h16"/>')
    o.append('</g>')
    for n, (x, y, anc) in lab.items():
        o.append(f'<text class="nl" x="{x}" y="{y}" text-anchor="{anc}">{n.replace("ISP", "ISP ")}</text>')
    for (x, y, t, anc, c) in proto:
        o.append(f'<text class="pl {c}" x="{x}" y="{y}" text-anchor="{anc}" font-size="{ps}">{t}</text>')
    for a in areas:
        if a[4]:
            o.append(f'<text class="sl" x="{a[5]}" y="{a[6]}" text-anchor="{a[7]}">{a[4]}</text>')
    o.append('</g></svg>')
    return "\n".join(o)

# Hero background: the same nodes and links, faint, across the whole hero.
# HERO_BOX gives, per layout, where the drawing sits in the hero (x0, x1, y0, y1 as 0-1
# fractions) and a curve p for x (1 = linear). The wide layout frames the whole hero:
# routers in a row along the top and bottom, hosts in the four corners. Phones use the
# lab's tall layout over the full hero height. The page's canvas reads the same values
# from data-box-*, so still and live frames match.
HERO_BOX = {"wide": (0.075, 0.955, 0.17, 0.86, 1.0), "narrow": (0.1, 0.9, 0.05, 0.95, 1.0)}
ARROWS = "M-5 -2.5h10M3 -5l2 2.5-2 2.5M5 2.5h-10M-3 0l-2 2.5 2 2.5"

def hero_positions(layout):
    q = {n["id"]: (n["tall"] if layout == "narrow" else n) for n in DATA["nodes"]}
    xs = [v["x"] for v in q.values()]; ys = [v["y"] for v in q.values()]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); X0, X1, Y0, Y1, p = HERO_BOX[layout]
    return {i: (round((X0 + ((v["x"] - x0) / (x1 - x0)) ** p * (X1 - X0)) * 100, 2),
                round((Y0 + (v["y"] - y0) / (y1 - y0) * (Y1 - Y0)) * 100, 2)) for i, v in q.items()}

def hero_mesh():
    bg, no = 'style="fill:var(--bg)"', 'style="fill:none"'
    o = ['<svg class="snap" focusable="false"><defs>',
         f'<g id="hm-rtr"><circle r="9" {bg}/><path d="{ARROWS}" stroke-width="1.2" {no}/></g>',
         f'<g id="hm-isp"><circle r="12.5" stroke-width=".9" {no}/><circle r="9" {bg}/><path d="{ARROWS}" stroke-width="1.2" {no}/></g>',
         f'<g id="hm-sw"><rect x="-12" y="-7" width="24" height="14" rx="3" {bg}/><path d="M-7 -2h14M7 2.5h-14" stroke-width="1.2" {no}/></g>',
         f'<g id="hm-host"><rect x="-8" y="-6" width="16" height="11" rx="2" {bg}/><path d="M-4 8h8" {no}/></g>',
         '</defs>']
    for layout in HERO_BOX:
        P = hero_positions(layout)
        o.append(f'<g class="{layout}"><g class="l">')
        for a, b, _ in LINKS:
            o.append(f'<line x1="{P[a][0]}%" y1="{P[a][1]}%" x2="{P[b][0]}%" y2="{P[b][1]}%"/>')
        o.append('</g><g class="n">')
        for n in DATA["nodes"]:
            ic = {"edge": "rtr", "core": "rtr"}.get(n["kind"], n["kind"])
            o.append(f'<use href="#hm-{ic}" x="{P[n["id"]][0]}%" y="{P[n["id"]][1]}%"/>')
        o.append('</g></g>')
    o.append('</svg>')
    return "\n".join(o)

LABEL = ("netops-intent-lab topology, 16 nodes: two internet providers, ISP 1 and ISP 2, each connected to both sites. "
         "Site A (AS 65001) and site B (AS 65002) each have two edge routers peering over iBGP, two core routers sharing a VRRP gateway over the access switch, "
         "OSPF between edge and core routers, and an access switch carrying VLANs to two hosts.")
def main():
    out = svg(wide, "t-wide", LABEL) + "\n" + svg(tall, "t-tall", LABEL)
    if "--write" not in sys.argv[1:]:
        print(out)
        return
    page = Path(__file__).resolve().parent.parent / "index.html"
    s = page.read_text(encoding="utf-8")
    a, b = "<!-- topology:start -->", "<!-- topology:end -->"
    if s.count(a) != 1 or s.count(b) != 1:
        sys.exit("index.html needs exactly one topology:start and one topology:end marker")
    i, j = s.index(a) + len(a), s.index(b)
    s = s[:i] + "\n" + out + "\n" + s[j:]
    a, b = "<!-- hero-mesh:start -->", "<!-- hero-mesh:end -->"
    if s.count(a) != 1 or s.count(b) != 1:
        sys.exit("index.html needs exactly one hero-mesh:start and one hero-mesh:end marker")
    i, j = s.index(a) + len(a), s.index(b)
    s = s[:i] + "\n" + hero_mesh() + "\n" + s[j:]
    for layout, box in HERO_BOX.items():
        attr = f'data-box-{layout}="' + " ".join(str(v) for v in box) + '"'
        s, n = re.subn(rf'(<div class="hmesh"[^>]*?) data-box-{layout}="[^"]*"', r"\1 " + attr, s)
        if n != 1:
            sys.exit(f"index.html needs one hmesh div with a data-box-{layout} attribute")
    # the page's motion layer reads the same data (packets on real links, real faults)
    tag = '<script type="application/json" id="topology-data">'
    if s.count(tag) != 1:
        sys.exit("index.html needs exactly one topology-data script")
    k = s.index(tag) + len(tag)
    s = s[:k] + json.dumps(DATA, separators=(",", ":")) + s[s.index("</script>", k):]
    page.write_text(s, encoding="utf-8")
    print("topology, hero mesh and topology-data written to index.html")


if __name__ == "__main__":
    main()
