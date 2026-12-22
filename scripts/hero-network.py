#!/usr/bin/env python3
"""Draw the hero background: a generic three-tier enterprise network.

    python3 scripts/hero-network.py           check that index.html matches hero-network.json
    python3 scripts/hero-network.py --write   write the still frame between <!-- hero-network:start -->
                                              and <!-- hero-network:end -->, and the page's
                                              hero-network-data copy of hero-network.json

The still frame is the first paint and what stays on screen without motion; the live canvas
in the page draws the same nodes, links and icons from the same data, so the two match.
Positions are percentages of the hero box; icons keep fixed pixel sizes and lines stay 1px.
This network is decoration, not the lab: the netops-intent-lab drawing comes from
topology.json and scripts/topology.py. Standard library only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "hero-network.json").read_text(encoding="utf-8"))
PAD = 3  # page-coloured box around each icon, so links stop at the icon's edge
# Icon styles are inline: page CSS does not reach the copies <use> makes of <defs> content.
# The same values as the canvas (and the page's --cyan and --bg).
BOX = "fill:var(--bg)"
ICON = ("fill:none;stroke:var(--cyan);stroke-opacity:.4;stroke-width:1.3;stroke-linecap:round;"
        "stroke-linejoin:round;vector-effect:non-scaling-stroke")


def still():
    o = ['<svg class="snap" focusable="false"><defs>']
    for name, lay in DATA["layouts"].items():
        s = lay["scale"]
        for kind, ic in DATA["icons"].items():
            w, h = ic["w"] * s, ic["h"] * s
            o.append(f'<g id="hn-{name}-{kind}"><rect x="{-w / 2 - PAD:g}" y="{-h / 2 - PAD:g}" '
                     f'width="{w + 2 * PAD:g}" height="{h + 2 * PAD:g}" style="{BOX}"/>'
                     f'<path transform="translate({-w / 2:g} {-h / 2:g}) scale({s:g})" d="{ic["d"]}" style="{ICON}"/></g>')
    o.append("</defs>")
    for name, lay in DATA["layouts"].items():
        P = {n["id"]: n for n in lay["nodes"]}
        o.append(f'<g class="{name}"><g class="l">')
        for l in lay["links"]:
            a, b = P[l["a"]], P[l["b"]]
            cls = ' class="x"' if l.get("cross") else ""
            o.append(f'<line{cls} x1="{a["x"]:g}%" y1="{a["y"]:g}%" x2="{b["x"]:g}%" y2="{b["y"]:g}%"/>')
        o.append('</g><g class="n">')
        for n in lay["nodes"]:
            o.append(f'<use href="#hn-{name}-{n["kind"]}" x="{n["x"]:g}%" y="{n["y"]:g}%"/>')
        o.append("</g></g>")
    o.append("</svg>")
    return "\n".join(o)


def render(s):
    a, b = "<!-- hero-network:start -->", "<!-- hero-network:end -->"
    if s.count(a) != 1 or s.count(b) != 1:
        sys.exit("index.html needs exactly one hero-network:start and one hero-network:end marker")
    i, j = s.index(a) + len(a), s.index(b)
    s = s[:i] + "\n" + still() + "\n" + s[j:]
    tag = '<script type="application/json" id="hero-network-data">'
    if s.count(tag) != 1:
        sys.exit("index.html needs exactly one hero-network-data script")
    k = s.index(tag) + len(tag)
    return s[:k] + json.dumps(DATA, separators=(",", ":")) + s[s.index("</script>", k):]


def main():
    page = ROOT / "index.html"
    s = page.read_text(encoding="utf-8")
    out = render(s)
    if "--write" in sys.argv[1:]:
        page.write_text(out, encoding="utf-8")
        print("hero network still frame and hero-network-data written to index.html")
    elif out != s:
        sys.exit("index.html is out of date: run python3 scripts/hero-network.py --write")
    else:
        print("ok: the hero network in index.html matches hero-network.json")


if __name__ == "__main__":
    main()
