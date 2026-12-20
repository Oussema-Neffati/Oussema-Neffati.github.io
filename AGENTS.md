# Oussema Neffati — personal portfolio site

Static one-page portfolio for a network & security engineering student (ESPRIT, Tunis) looking for a 6-month PFE internship from January 2027. Audience: recruiters and engineers at Tunisian network/security integrators and operators. Its job: in under a minute, show who I am, my main project (netops-intent-lab) with real results, and how to contact me or download my CV.

## Stack and files
- Plain HTML + CSS + a little vanilla JS. No framework, no build step, no npm dependencies in the site itself.
- `index.html` — the whole site (styles and script inline).
- `photo.jpg` — portrait (480×480). `Oussema-Neffati-CV.pdf` — the CV linked by "Download CV".
- `DESIGN.md` — design decisions. Read it before any visual change and update it when a decision changes.
- `CNAME` — custom domain for GitHub Pages (add once the domain is claimed; one line, e.g. `oussemaneffati.me`).
- Hosted on GitHub Pages from the `main` branch of `Oussema-Neffati/Oussema-Neffati.github.io`.

## Commands
- Preview locally: `python3 -m http.server 8000` then open http://localhost:8000
- Anti-slop check: `npx impeccable detect .`
- Visual check: use the Playwright MCP to screenshot at 375px and 1440px wide, in light and dark mode.
- Quality check: use the Chrome DevTools MCP `lighthouse_audit` on the local preview. Targets: Accessibility ≥ 95, Performance ≥ 90, SEO ≥ 90.

## Content rules (important)
- Never invent facts, numbers, skills, dates or testimonials. Every claim must match the CV, the GitHub repos, or a fact I have confirmed directly (listed below). If something is in none of these, ask me before using it.
- Facts I have confirmed that are not (or not exactly) in the CV:
  - Served as a lieutenant for about 1.5 years after the Military Academy.
  - Mobility: open to Tunis, Sousse, Sfax or remote.
  - Skills: port security, Git.
  - netops-intent-lab dates: Oct–Nov 2026.
- netops-intent-lab numbers are the v2 ones only: 16 nodes, 100 checks in ~12 s, ~70 s deploy, 9/9 faults caught by the validator vs 1/9 for ping-only, 3 real bugs found. Never use v1 numbers (10 nodes, 40 checks, 8/8 vs 4/8, ~25 s).
- Student tone. No expert claims ("I architect enterprise networks"). Python and Ansible are "working knowledge", not expert.
- Do not list Zabbix or IPsec as skills. CCNA is "in preparation" until I say I passed.
- Do not put my phone number on the page.

## Design rules
- Follow DESIGN.md. Use the frontend-design and impeccable skills for any visual work.
- No purple gradients, no emoji icons, no nested cards, no generic hero copy, no stock illustrations.
- Network diagrams: standard network-diagram style, white background, large readable labels. No Mermaid.
- Must work at 360px wide with no horizontal scroll, visible keyboard focus, prefers-reduced-motion respected, alt text on images.

## Definition of done
1. `npx impeccable detect .` reports no new issues.
2. Screenshots at 375px and 1440px reviewed, light and dark.
3. Lighthouse targets above met.
4. All links work (GitHub repos, LinkedIn, CV PDF).
5. DESIGN.md updated if a design decision changed.
6. Small commit with a clear message (one change per commit). Never push without me asking.
