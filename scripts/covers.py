#!/usr/bin/env python3
"""Draw the case-study covers: one 16:9 line drawing per case, in the site's style.

    python3 scripts/covers.py           check that index.html holds the current covers
    python3 scripts/covers.py --write   replace them in index.html, between
                                        <!-- cover:cs-0N:start --> and <!-- cover:cs-0N:end -->

Every cover is built from the project's real content only, no pictures:
  CS-01  netops-intent-lab: the real 16 nodes and 22 links from topology.json, with 9/9 vs 1/9.
  CS-02  SOC environment (CV and the case text): 4 zones behind OPNsense and pfSense,
         6 platforms of which 3 are named (Wazuh, Suricata, TheHive). The zones have no
         public names, so they are numbered; which firewall fronts which zone is not drawn.
  CS-03  devsecops-student-management: the Jenkinsfile's stages in order, with its four
         blocking gates (Gitleaks, the SonarQube quality gate, Trivy, Nmap; from the final
         project report); checkout, push and verification are left out.
  CS-04  ccna-master-lab (FINAL-DEVICE-SUMMARY.md): ISP, R1, CSW1/2 with Po1, DSW-A1/A2,
         DSW-B1/B2 and the four access switches, per office; endpoints left out.
  CS-05  network-security-lab (README): Kali Linux against Metasploitable on 192.168.43.0/24,
         the three attacks, Wireshark, and the documented mitigations.
Colours come from the page's CSS (classes under .cv), so the covers follow the theme.
The covers are aria-hidden: the same facts are in each case's text. Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
TOPO = json.loads((ROOT / "topology.json").read_text(encoding="utf-8"))
W, H = 640, 360


def svg(body):
    return (f'<svg class="cv" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">'
            + "".join(body) + "</svg>")


def text(x, y, s, size, cls, anchor="start"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}"{a}>{s}</text>'


def box(cx, cy, w, h, cls, r=8):
    return f'<rect x="{cx - w / 2:g}" y="{cy - h / 2:g}" width="{w:g}" height="{h:g}" rx="{r}" class="{cls}"/>'


def line(x1, y1, x2, y2, cls="l"):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" class="{cls}"/>'


def head(big, rest, sub):
    """Headline (accent part, then ink part) and a muted sub-line, top left."""
    return [f'<text x="36" y="78" font-size="48" class="t"><tspan class="a">{big}</tspan>{rest}</text>',
            text(36, 112, sub, 21, "s")]


def cs01():
    """The lab's real 16 nodes and 22 links (positions from topology.json), under 9/9 vs 1/9."""
    k = 0.5                         # the CS-01 drawing is 1200 x 380; scale it to 600 wide
    pos = {n["id"]: (20 + n["x"] * 1200 * k, 178 + (n["y"] * 380 - 120) * k * 1.45) for n in TOPO["nodes"]}   # a little taller than to scale
    kind = {n["id"]: n["kind"] for n in TOPO["nodes"]}
    site = {n["id"]: n["site"] for n in TOPO["nodes"]}
    b = head("9/9", " vs 1/9", "injected faults caught: my validator vs ping")
    for s, label in (("A", "SITE A"), ("B", "SITE B")):
        xs = [pos[i][0] for i in pos if site[i] == s]; ys = [pos[i][1] for i in pos if site[i] == s]
        x0, x1, y0, y1 = min(xs) - 22, max(xs) + 22, min(ys) - 26, max(ys) + 26
        b.append(f'<rect x="{x0:g}" y="{y0:g}" width="{x1 - x0:g}" height="{y1 - y0:g}" rx="14" class="zone"/>')
        b.append(text((x0 + x1) / 2, y1 + 28, label, 18, "mo", "middle"))
    b.append(text(pos["ISP1"][0], pos["ISP1"][1] - 20, "ISP 1", 18, "mo", "middle"))
    b.append(text(pos["ISP2"][0], pos["ISP2"][1] + 34, "ISP 2", 18, "mo", "middle"))
    for l in TOPO["links"]:
        (x1, y1), (x2, y2) = pos[l["a"]], pos[l["b"]]
        b.append(line(x1, y1, x2, y2, "la" if l["type"] in ("wan", "ospf", "ibgp") else "l"))
    for i, (x, y) in pos.items():
        k_ = kind[i]
        if k_ == "isp":
            b.append(f'<circle cx="{x:g}" cy="{y:g}" r="10" class="n"/>')
        elif k_ in ("edge", "core"):
            b.append(box(x, y, 20, 20, "n", 5))
        elif k_ == "sw":
            b.append(box(x, y, 26, 14, "n", 4))
        else:
            b.append(f'<circle cx="{x:g}" cy="{y:g}" r="6" class="nm"/>')
    return svg(b)


def cs02():
    """4 zones behind OPNsense and pfSense; 6 platforms, 3 of them named."""
    b = head("4 zones", ", 6 platforms", "a segmented SOC environment behind two firewalls")
    for cx, name in ((230, "OPNsense"), (410, "pfSense")):
        b.append(line(cx, 196, cx, 236))
        b.append(box(cx, 176, 150, 44, "g", 10))
        b.append(text(cx, 183, name, 20, "lb", "middle"))
    b.append(line(80, 236, 560, 236))
    for i, cx in enumerate((92, 244, 396, 548)):
        b.append(line(cx, 236, cx, 258))
        b.append(box(cx, 282, 128, 48, "nm", 10))
        b.append(text(cx, 289, f"Zone {i + 1}", 20, "lb", "middle"))
    b.append(text(320, 340, "Wazuh · Suricata · TheHive · and 3 more platforms", 19, "s", "middle"))
    return svg(b)


def cs03():
    """The Jenkinsfile's stages; the four blocking gates in accent."""
    b = head("4", " blocking gates", "Trivy: 9 critical CVEs, 7 fixed, 2 accepted as risks")
    rows = [[("Gitleaks", True), ("SonarQube", True), ("Build image", False), ("Trivy", True)],
            [("Deploy K8s", False), ("Nmap", True), ("ZAP", False), ("Monitoring", False)]]
    w, h, gap, x0 = 130, 50, 18, 33
    ys = (190, 290)
    cx = lambda j: x0 + w / 2 + j * (w + gap)
    for r, row in enumerate(rows):
        y = ys[r]
        for j in range(3):
            b.append(line(cx(j) + w / 2, y, cx(j + 1) - w / 2, y))
            b.append(f'<path d="M{cx(j + 1) - w / 2 - 7:g} {y - 5}l7 5-7 5" class="l"/>')
    # row 1 to row 2: down the right edge, back along the middle, down into the first box
    x3, x0c = cx(3), cx(0)
    b.append(f'<path d="M{x3:g} {ys[0] + h / 2:g}V240H{x0c:g}V{ys[1] - h / 2 - 1:g}" class="l"/>')
    b.append(f'<path d="M{x0c - 5:g} {ys[1] - h / 2 - 8:g}l5 7 5-7" class="l"/>')
    for r, row in enumerate(rows):
        for j, (name, gate) in enumerate(row):
            b.append(box(cx(j), ys[r], w, h, "g" if gate else "nm", 10))
            b.append(text(cx(j), ys[r] + 7, name, 20, "lb", "middle"))
    b.append(box(426, 342, 14, 14, "g", 3))
    b.append(text(441, 347, "blocking gate", 17, "s"))
    return svg(b)


def cs04():
    """ccna-master-lab: the routed and switched tree, per office."""
    b = head("17", " devices, 8 faults", "6 VLANs · 7 OSPF routers · HSRP · LACP · ACLs · NAT")
    R1, ISP = (320, 158), (470, 158)
    CSW = {"CSW1": (170, 208), "CSW2": (470, 208)}
    DSW = {"DSW-A1": (90, 262), "DSW-A2": (240, 262), "DSW-B1": (400, 262), "DSW-B2": (550, 262)}
    ASW = {"ASW-A1": (90, 318), "ASW-A2": (240, 318), "ASW-B1": (400, 318), "ASW-B2": (550, 318)}
    for x0, x1, name in ((22, 308, "OFFICE A"), (332, 618, "OFFICE B")):
        b.append(f'<rect x="{x0}" y="238" width="{x1 - x0}" height="106" rx="14" class="zone"/>')
    b.append(line(*R1, *ISP, "la"))
    for c in CSW.values():
        b.append(line(*R1, *c, "la"))
    b.append(line(*CSW["CSW1"], *CSW["CSW2"], "la d"))
    for d, c in (("DSW-A1", "CSW1"), ("DSW-A2", "CSW1"), ("DSW-B1", "CSW2"), ("DSW-B2", "CSW2")):
        b.append(line(*DSW[d], *CSW[c], "la"))
    for a, ds in (("ASW-A1", ("DSW-A1", "DSW-A2")), ("ASW-A2", ("DSW-A1", "DSW-A2")),
                  ("ASW-B1", ("DSW-B1", "DSW-B2")), ("ASW-B2", ("DSW-B1", "DSW-B2"))):
        for d in ds:
            b.append(line(*ASW[a], *DSW[d]))
    b.append(text(320, 199, "Po1", 16, "mo", "middle"))
    for name, (x, y) in [("R1", R1), ("ISP", ISP)] + list(CSW.items()) + list(DSW.items()):
        b.append(box(x, y, 92, 30, "n", 7))
        b.append(text(x, y + 6, name, 16, "mo lbm", "middle"))
    for name, (x, y) in ASW.items():
        b.append(box(x, y, 92, 30, "nm", 7))
        b.append(text(x, y + 6, name, 16, "mo lbm", "middle"))
    return svg(b)


def cs05():
    """network-security-lab: three attacks from Kali against Metasploitable."""
    b = head("3", " attacks on the wire", "192.168.43.0/24 · every attack captured in Wireshark")
    b.append(box(120, 232, 170, 120, "g", 12))
    b.append(text(120, 228, "Kali Linux", 21, "lb", "middle"))
    b.append(text(120, 254, "attacker", 18, "s", "middle"))
    b.append(box(520, 232, 170, 120, "nm", 12))
    b.append(text(520, 228, "Metasploitable", 21, "lb", "middle"))
    b.append(text(520, 254, "victim", 18, "s", "middle"))
    for y, name, cls in ((196, "ARP spoofing", "la"), (238, "TCP SYN flood", "la"), (280, "Smurf (via broadcast)", "la d")):
        b.append(line(205, y, 428, y, cls))
        b.append(f'<path d="M427 {y - 6}l8 6-8 6" class="la"/>')
        b.append(text(320, y - 9, name, 18, "s", "middle"))
    b.append(text(320, 334, "Mitigations: DAI · SYN cookies · uRPF", 19, "s", "middle"))
    return svg(b)


COVERS = {"cs-01": cs01, "cs-02": cs02, "cs-03": cs03, "cs-04": cs04, "cs-05": cs05}


def main():
    page = PAGE.read_text(encoding="utf-8")
    out, stale = page, []
    for key, make in COVERS.items():
        start, end = f"<!-- cover:{key}:start -->", f"<!-- cover:{key}:end -->"
        m = re.search(re.escape(start) + r"(.*?)" + re.escape(end), out, re.S)
        if not m:
            sys.exit(f"missing markers for {key} in index.html")
        new = make()
        if len(new.encode()) > 30_000:
            sys.exit(f"{key}: cover is {len(new.encode())} bytes, over 30 KB")
        if m.group(1) != new:
            stale.append(key)
            out = out[:m.start(1)] + new + out[m.end(1):]
    if "--write" in sys.argv:
        PAGE.write_text(out, encoding="utf-8")
        print("covers written:", ", ".join(f"{k} {len(COVERS[k]().encode())} B" for k in COVERS))
    elif stale:
        sys.exit("stale covers in index.html: " + ", ".join(stale) + " (run with --write)")
    else:
        print("ok: the covers in index.html match scripts/covers.py")


if __name__ == "__main__":
    main()
