# Design decisions

## Current direction (v2, December 2026)
- Layout: two columns on desktop. Left column is sticky (photo, name, role, one-line pitch, "open to PFE" pill, section nav with active indicator, GitHub/LinkedIn/Email/Download CV). Right column scrolls: About, Featured project, Projects, Experience, CV, Contact. Stacks to one column under 1000px. On desktop screens up to 960px tall the sidebar goes compact (72px avatar, tighter nav, the four buttons on one row) so it fits at 1366×700 and 1280×720; if it still does not fit (very short or narrow windows) it scrolls inside itself. Under 1000px the sidebar nav is replaced by a sticky top bar of section links (`.mnav`, 48px tall links, accent underline on the active section); it scrolls sideways when the links do not fit and keeps the active link in view.
- Inspiration: Brittany Chiang's sticky-sidebar layout; Paco Coursey's mostly-text restraint.
- Type: Geist (Google Fonts), one family. Headings 750 weight with slight negative tracking.
- Colour: light `#f6f7f9` background, white surfaces, ink `#0d1321`, muted `#5a6375`, accent blue `#1f5eff`. Dark mode follows the visitor's system (`#0a0e17` background, accent `#7aa2ff`).
- Solid blue fills with white text (contact block, CV download buttons, sidebar CV hover) use `--cta`: `#1f5eff` light, `#1d4ed8` dark. Never put white text on the dark-mode accent `#7aa2ff` (2.5:1). The CV strip stays a dark slab in both modes (`#0d1321` light, `#16213b` dark) instead of inverting.
- Pills (the "open to PFE" pill and tags) use `--soft` backgrounds with `--pill-ink` text: `#1952e6` light (5.4:1 on `#e8efff`; plain accent was 4.44:1), `#7aa2ff` dark.
- Signature element: the netops-intent-lab topology diagram (inline SVG, white panel) in the Featured project card. Two versions in the HTML, switched by a container query on the panel width: the full diagram (with hosts) when the panel is 590px or wider, and a simplified one (no hosts, names inside the nodes, site titles under each site, max 420px wide) below that. Labels never cross links: site titles sit between the ISP cross-links, OSPF is a dashed area around the edge and core routers with its caption on the border, iBGP labels the edge link and VRRP the core link. Keep rendered labels at 11px or more at every width.
- Motion: only a soft cursor-following glow (off on touch and with reduced motion) and nav indicator transitions.

## Open improvements (do these with Claude Code, one at a time)
1. Self-host the Geist font (download woff2 into `fonts/`) so the site does not depend on Google Fonts.
2. Add one real screenshot: validator output in the terminal (100 checks passing) or the fault ledger table, under the Featured project stats.
3. Rewrite the About text in my own words (I write it, Claude only edits grammar).
4. Add `<meta>` for social previews (og:image is photo.jpg) and a `sitemap.xml` + `robots.txt`.
5. Consider a short "How I use AI" note in the footer (honest, one sentence).
6. Run impeccable critique + Lighthouse and fix what they find.
