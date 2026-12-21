#!/usr/bin/env python3
"""Draw the netops-intent-lab topology: the site's signature line drawing.

    python3 scripts/topology.py           print both SVGs (wide and tall)
    python3 scripts/topology.py --write   replace them in index.html, between
                                          <!-- topology:start --> and <!-- topology:end -->

Nodes and links are the lab's real ones (github.com/Oussema-Neffati/netops-intent-lab):
2 ISPs, and per site 2 edge routers (iBGP), 2 core routers (VRRP), OSPF between them,
1 access switch and 2 hosts: 16 nodes. Colours come from the page's CSS (currentColor).
Standard library only.
"""
import sys
from pathlib import Path

# Links as in intent/network.yml of netops-intent-lab, with the lab's link IDs.
# There is no core-to-core link: VRRP runs over the trunks through the access switch.
LINKS = [("ISP1", "A-E1", "W1"), ("ISP2", "A-E2", "W2"), ("ISP1", "B-E1", "W3"), ("ISP2", "B-E2", "W4")]
for s in "AB":
    h = s.lower()
    LINKS += [(f"{s}-E1", f"{s}-C1", f"{s}1"), (f"{s}-E1", f"{s}-C2", f"{s}2"),
              (f"{s}-E2", f"{s}-C1", f"{s}3"), (f"{s}-E2", f"{s}-C2", f"{s}4"),
              (f"{s}-E1", f"{s}-E2", f"{s}5"),                      # edge cross-link, carries iBGP
              (f"{s}-C1", f"{s}-SW", f"{s}-T1"), (f"{s}-C2", f"{s}-SW", f"{s}-T2"),   # trunks
              (f"{s}-SW", f"h-{h}1", f"{s}-H1"), (f"{s}-SW", f"h-{h}2", f"{s}-H2")]

def kind(n):
    if n.startswith("ISP"): return "isp"
    if n.endswith("SW"): return "sw"
    if n.startswith("h-"): return "host"
    return "rtr"

def wide():
    W, H = 1200, 380
    pos = {"ISP1": (600, 120), "ISP2": (600, 270)}
    lab = {"ISP1": (600, 88, "middle"), "ISP2": (600, 316, "middle")}
    A = {"E1": (455, 120), "E2": (455, 270), "C1": (305, 120), "C2": (305, 270), "SW": (175, 195), "h1": (62, 135), "h2": (62, 255)}
    for s, mir in (("A", False), ("B", True)):
        f = (lambda x: W - x) if mir else (lambda x: x)
        for k, (x, y) in A.items():
            name = f"{s}-{k}" if not k.startswith("h") else f"h-{s.lower()}{k[1]}"
            pos[name] = (f(x), y)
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
    pos = {"ISP1": (100, 360), "ISP2": (240, 360)}
    lab = {"ISP1": (66, 365, "end"), "ISP2": (274, 365, "start")}
    A = {"E1": (100, 280), "E2": (240, 280), "C1": (100, 190), "C2": (240, 190), "SW": (170, 118), "h1": (112, 58), "h2": (228, 58)}
    for s, mir in (("A", False), ("B", True)):
        f = (lambda y: H - y) if mir else (lambda y: y)
        for k, (x, y) in A.items():
            name = f"{s}-{k}" if not k.startswith("h") else f"h-{s.lower()}{k[1]}"
            pos[name] = (x, f(y))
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
    page.write_text(s[:i] + "\n" + out + "\n" + s[j:], encoding="utf-8")
    print("topology written to index.html")


if __name__ == "__main__":
    main()
