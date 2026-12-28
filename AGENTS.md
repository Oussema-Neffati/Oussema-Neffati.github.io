# Oussema Neffati — personal portfolio site

Static one-page portfolio for a network & security engineering student (ESPRIT, Tunis) looking for a 6-month PFE internship from January 2027. Audience: recruiters and engineers at Tunisian network/security integrators and operators. Its job: in under a minute, show who I am, my main project (netops-intent-lab) with real results, and how to contact me or download my CV.

## Stack and files
- Plain HTML + CSS + a little vanilla JS. No framework, no build step, no npm dependencies in the site itself.
- `index.html` — the whole site (styles and script inline).
- `topology.json` — the netops-intent-lab topology as data: 16 nodes (0–1 positions, kind, site), the 22 real links with their lab IDs, and the faults from the fault ledger that map to one link. Single source for `scripts/topology.py` and the CS-01 packets and faults.
- `hero-network.json` — the hero background: a generic three-tier enterprise network (not the lab), positions in percent of the hero box, icon paths, links. Single source for `scripts/hero-network.py` and the hero canvas.
- `reference/` — design exports (e.g. `reference/hero-target.html`, the approved hero). Git-ignored, never deployed.
- `content/my-lines.md` — my own lines, copied into index.html by `scripts/my-lines.py`.
- `portrait-cut-600.webp`, `portrait-cut-1000.webp`, `portrait-cut-1000.png` — the hero portrait: a cut-out (transparent background, 2:3) of `portrait.jpg`. 600 for phones, 1000 for desktop, PNG as the fallback.
- `portrait.jpg` (1000×1500) and `portrait-900.jpg` (600×900) — my uncropped originals, 2:3. The source for the cut-out.
- `photo.jpg` — square portrait (480×480), used only as the social preview image (`og:image`).
- `badges/` — the real Credly badge images (110×110 PNG), downloaded from the public badge pages.
- `icons/tools.svg` — official tool logos, single colour (currentColor): from Simple Icons (CC0, except Git CC BY 3.0 and Jenkins CC BY-SA 3.0, credited in the file), or from the project's own official site or repository (Containerlab, FRRouting, Wazuh, TheHive), with the source URL in a comment. A tool without an official SVG gets none (Suricata, Gitleaks, Nmap); never draw one. Protocols stay text-only.
- `covers/` — the case-study covers (1600×900 WebP, my own screenshots and layouts), one per case, light versions.
- `Oussema-Neffati-CV.pdf` — the CV linked by "Download CV".
- `DESIGN.md` — design decisions. Read it before any visual change and update it when a decision changes.
- `CNAME` — custom domain for GitHub Pages (add once the domain is claimed; one line, e.g. `oussemaneffati.me`).
- Hosted on GitHub Pages from the `main` branch of `Oussema-Neffati/Oussema-Neffati.github.io`.

## Commands
- My lines: `python3 scripts/my-lines.py` (check) or `--write` (copy from content/my-lines.md into index.html)
- Topology drawing: `python3 scripts/topology.py --write` (regenerates the signature SVGs and the page's copy of topology.json in index.html)
- Hero network: `python3 scripts/hero-network.py` (check) or `--write` (regenerates the hero's still frame and the page's copy of hero-network.json)
- Preview locally: `python3 -m http.server 8000` then open http://localhost:8000
- Anti-slop check: `npx impeccable detect .`
- Visual check: use the Playwright MCP to screenshot at 375px, 1366px, 1440px and 1920px wide. Use one browser at a time and close it after each check.
- Quality check: use the Chrome DevTools MCP `lighthouse_audit` on the local preview. Targets: Accessibility ≥ 95, Performance ≥ 90, SEO ≥ 90.

## Content rules (important)
- Never invent facts, numbers, skills, dates or testimonials. Every claim must match the CV, the GitHub repos, or a fact I have confirmed directly (listed below). If something is in none of these, ask me before using it.
- Facts I have confirmed that are not (or not exactly) in the CV:
  - Served as a lieutenant for 2 years after the Military Academy.
  - NEXT CONSULT internship (Jul–Aug 2026, Tunis, hybrid), title "Network & security engineering intern". Subject: technical design of an open-source MSSP architecture (client sites linked to a central SOC by site-to-site IPsec VPN).
    - Built vs designed (never blur this): built = the Wazuh prototype (Docker on VMware, SSH brute-force detection, email alert through a Postfix relay) and the network part in Cisco Packet Tracer (6 VLANs, router-on-a-stick, static routing, extended ACLs). Designed only, not deployed = the IPsec tunnel, Zabbix, TheHive and MISP. Never say these were deployed or running.
  - Mobility: open to Tunis, Sousse, Sfax or remote.
  - Skills: port security, Git.
  - netops-intent-lab dates: Oct–Nov 2026.
  - Certifications and courses (show as a compact grouped list: name, issuer, date; the real Credly badge image and a "Verify on Credly" button when there is a Credly link, otherwise a Verify link or none). Links checked logged-out on 2026-12-21 (Networking Basics and AWS Academy on 2026-12-22); Credly links must be the public `credly.com/badges/<id>` form, never `credly.com/earner/earned/...` (that one needs a login).
    - In progress: CCNA 200-301 (Cisco). No link.
    - Cisco Networking Academy:
      - CyberOps Associate, Jan 2026. Label it as the NetAcad course, not the 200-201 exam, until I say I passed 200-201. https://www.credly.com/badges/c01775e6-d186-479f-a620-4dbbc16191cd
      - Introduction to Cybersecurity, Dec 2025. https://www.credly.com/badges/a0af3b1b-56a2-4799-ae3a-f2581c5e904f
      - Networking Basics, Sep 2026. https://www.credly.com/badges/006cc868-7911-475e-bc86-178d14eb69f1
    - Short courses:
      - The Linux Foundation, Cybersecurity Essentials (LFC108), Jan 2026, ID LF48dfcpxs4h. https://www.credly.com/badges/cc595f5a-6bd5-44f5-8d9e-0a1200392b79
      - The Linux Foundation, Authentication & Authorization for Web/API (LFEL1004, code from the badge page), Jan 2026, ID LF-nkhsdcro20. https://www.credly.com/badges/97bbe0f3-0fc2-4f4b-a3e5-7531e9ee50b6
      - The Linux Foundation, XSS Exploits and Defenses (LFEL1010), Feb 2026. https://www.credly.com/badges/892be005-47fe-418a-869d-a38580b7760e
      - Coursera, Vulnerability Scanning with Nmap: Network Scanning, Nov 2025. https://www.coursera.org/account/accomplishments/verify/I3PMCAE02L4C
      - AWS Academy, Cloud Security Foundations, Nov 2026 (month confirmed by me on 2026-12-22). Show it as "Cloud Security Foundations (AWS Academy)"; in the ticker "AWS Cloud Security Foundations". https://www.credly.com/badges/369192c6-1c27-4c24-8ed2-d308e6227536
- netops-intent-lab numbers are the v2 ones only: 16 nodes, 100 checks in ~12 s, ~70 s deploy, 9/9 faults caught by the validator vs 1/9 for ping-only, 3 real bugs found. Never use v1 numbers (10 nodes, 40 checks, 8/8 vs 4/8, ~25 s).
- Student tone. No expert claims ("I architect enterprise networks"). Python and Ansible are "working knowledge", not expert.
- Do not list Zabbix or IPsec as skills (they appear only in the internship entry, as designed, not deployed). CCNA is "in preparation" until I say I passed.
- Do not put my phone number on the page.
- My own lines live in `content/my-lines.md` (case-study Problem lines, the Lieutenant sentence, the contact text). That file is the source: never edit those lines in `index.html` or reword them; copy them with `python3 scripts/my-lines.py --write`, and check with `python3 scripts/my-lines.py`.
- Hero headline (mine): "Ping says it's up. That doesn't mean it's right.", with the sub-line "My validator caught 9 of 9 injected faults; ping caught 1." The headline lines live in content/my-lines.md (hero-headline-1, hero-headline-2); the earlier headline "Ping caught 1 of 9 faults. My validator caught all 9." is kept there as an alternative.
- Notes section: hidden until I write the posts. No placeholder posts on the live site, and never write posts for me.

## Design rules
- Follow DESIGN.md. Use the frontend-design and impeccable skills for any visual work.
- No purple gradients, no emoji icons, no nested cards, no generic hero copy, no stock illustrations.
- Signature visual: the netops-intent-lab topology as a line drawing in dark cyan, full width under the hero, with the 9/9 vs 1/9 caption. It is generated by `scripts/topology.py` from the lab's real nodes and links; never add nodes or links the lab doesn't have, and keep labels clear of lines.
- Hero background: a generic three-tier enterprise network (cloud, firewall and DMZ server, core, distribution and access switches, devices) from `hero-network.json`, faint, with thin fixed-size line icons and 1px lines; positions are percentages of the hero box. Only packets move. The cloud, firewall and the network's centre sit on the page's centre line, and the whole network stays inside the hero. It shows through the portrait's faded edges, a soft-edged hole in its mask, placed on the text block, keeps it at about 5% under the text (mask the network; never lay a semi-transparent page-colour panel over it, which shows an edge on the light page), and on phones it is an upright, simpler version behind the portrait, faded out above the text. No fault story in the hero: injected faults appear only in the CS-01 drawing, which stays the lab's real topology. The still frame (first paint, reduced motion) must match the live canvas: regenerate it with `scripts/hero-network.py --write`.
- Portrait: the cut-out stands directly on the page, with no card or frame; its cropped sides and bottom fade into the background. Keep width and height set. On desktop the text block and the portrait are centred on the same line (see DESIGN.md).
- Header: transparent (no background, no border) and readable over the content; section links with the current one in cyan; a 44px menu button below 900px. Light theme only: no dark theme, no theme or Motion button. Any new cut-out is made locally, never by uploading the photo to a service.
- Detailed network diagrams in repos and docs: standard network-diagram style, white background, large readable labels. No Mermaid.
- Must work at 360px wide with no horizontal scroll, visible keyboard focus, prefers-reduced-motion respected, alt text on images.
- Hover effects (about 0.2s ease) also apply on `:focus-visible`; the small movements run only with animation on.

## Motion rules
- One switch: the `anim` class on `<html>`, on unless the visitor prefers reduced motion (no button, nothing stored). Without it nothing animates: no packets, no ticker, no count-ups, no fade-ins, no transitions. The delivery counter and the rail stay visible and follow the scroll (the number updates, the rail fill and dot jump to the position).
- At most one network animation runs at a time (hero or the CS-01 drawing, whichever is more on screen), and none while the tab is hidden.
- Moving parts are decorative and `aria-hidden`; the same information is always in the text.
- Nothing that moves or sticks may cover content. The delivery counter (0% to 100% of the page scrolled, labelled "delivered") sits small in the bottom-right corner from 1440px wide, in the top bar from 768 to 1439px, and below 768px in the bottom-right corner again as a small chip on the page colour at 85% (the one thing allowed to sit over text, because its background keeps both readable). The footer line shares the corner counter's centre line at the end of the page. The rail (1320px and up, and a slimmer one below 768px with a 30px content gutter) is one fixed strip with no children and no transforms (so nothing can drift apart on iOS) that paints, from its centre, a 14px cyan dot (10px on phones) with a soft halo, a 2px cyan fill down to the dot's centre and a 2px dim track from the very top to the very bottom of the window, above the top bar. The dot's centre (`--ry`, whole pixels, the only thing the script sets) runs from the top edge (0%) to the bottom edge (100%), half clipped at each end. No markers on the strip itself; from 1320px each section has a rail node tag on its top rule (see DESIGN.md). Check the photo tag, the Verify links and the contact rows at 1366, 1440 and 1920 after any change to them.
- The ticker is the only marquee. It must stay pausable (hover, focus-within, reduced motion) and keep faded edges; its two detector waivers in index.html say why.
- External links (GitHub, Credly, Coursera, LinkedIn) open in a new tab with `rel="noopener noreferrer"`, a small arrow and hidden "(opens in a new tab)". The CV PDF (top button and contact row) also opens in a new tab, with the hidden text but no arrow; anchors and mailto do not.
- No layout shift (CLS 0), smooth on a mid-range phone (check with a DevTools trace at 4x CPU slowdown).

## Working environment
- Never auto-start Docker, lab containers or other heavy tools during site work. The site needs only Python's http.server and one browser at a time.

## Definition of done
1. `npx impeccable detect .` reports no new issues.
2. Screenshots at 375px, 1366px, 1440px and 1920px reviewed.
3. Lighthouse targets above met (mobile and desktop), plus a phone performance trace and a reduced-motion check.
4. All links work (GitHub repos, LinkedIn, CV PDF).
5. DESIGN.md updated if a design decision changed.
6. Small commit with a clear message (one change per commit). Never push without me asking.
