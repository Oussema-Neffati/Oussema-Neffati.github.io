---
name: Oussema Neffati portfolio
description: One-page portfolio told as a route of nine dated hops, from the Military Academy to the visitor's PFE.
colors:
  band: "#2234c4"
  band-dark: "#1b2aa0"
  band-deep: "#18258f"
  band-deep-dark: "#121c73"
  on-band: "#dfe3ff"
  amber: "#ffb000"
  warn: "#b77d00"
  next-ink: "#7a5300"
  next-fill: "#fff7e0"
  next-fill-dark: "#30250a"
  bg: "#ffffff"
  bg-dark: "#0b1029"
  wash: "#f2f4fb"
  wash-dark: "#121a3d"
  ink: "#10163a"
  ink-dark: "#e9ecff"
  muted: "#4d5577"
  muted-dark: "#b0b7da"
  rule: "#d9ddec"
  rule-dark: "#2a3363"
  accent: "#2234c4"
  accent-dark: "#a3adff"
  weak: "#6a7090"
  weak-dark: "#9097bb"
  chip: "#e6e9f8"
  chip-dark: "#1d2654"
  chip-ink: "#26306b"
  chip-ink-dark: "#c9cffa"
  find-line: "#9aa0b8"
  find-line-dark: "#5a6290"
  selection: "#c9d0ff"
  selection-dark: "#3a47b8"
  diagram-ink: "#0d1321"
  diagram-site: "#f3f6fc"
typography:
  name:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "56px"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "-0.025em"
  result-big:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "132px"
    fontWeight: 900
    lineHeight: 0.82
    letterSpacing: "-0.04em"
  result-small:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "64px"
    fontWeight: 900
    lineHeight: 0.82
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "34px"
    fontWeight: 900
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  section:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "30px"
    fontWeight: 900
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: 1.15
  body:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.4
  hop-number:
    fontFamily: "Martian Mono, ui-monospace, monospace"
    fontSize: "14px"
    fontWeight: 500
    fontFeature: "tnum"
rounded:
  pill: "25px"
  card: "12px"
  finding: "10px"
  chip: "12px"
  link: "8px"
  ring: "50%"
spacing:
  gutter: "40px"
  gutter-phone: "16px"
  section: "56px"
  section-phone: "36px"
  max-width: "1240px"
components:
  button-cv:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "50px"
  button-cv-hover:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.band-dark}"
  button-mail:
    backgroundColor: "{colors.band}"
    textColor: "{colors.bg}"
    rounded: "{rounded.pill}"
    padding: "0 22px"
    height: "50px"
  button-mail-hover:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.band-dark}"
  hop-ring:
    backgroundColor: "{colors.band}"
    textColor: "{colors.bg}"
    typography: "{typography.hop-number}"
    rounded: "{rounded.ring}"
    size: "46px"
  hop-ring-here:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.band}"
    size: "58px"
  tag:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.chip-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.chip}"
    padding: "3px 10px"
  finding:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.ink}"
    rounded: "{rounded.finding}"
    padding: "12px 16px"
  diagram-panel:
    backgroundColor: "{colors.bg}"
    rounded: "{rounded.card}"
    width: "820px"
---

# Design System: Oussema Neffati portfolio

Read this before any visual change. Update it when a design decision changes. All values below come from the shipped `index.html` (commit b0a4785). Light values are in the frontmatter; `-dark` slugs are the dark-mode values. Both come from one `light-dark()` custom property each.

## Overview

**Creative North Star: "The Route"**

The page is a route of nine dated hops, drawn as one line: Military Academy, Lieutenant, ESPRIT, SOC lab, NEXT CONSULT, CCNA lab, netops-intent-lab, DevSecOps, and hop 9, "Your PFE". It reads like a traceroute that ends at the visitor's company. A recruiter sees who Oussema is, where Oussema has been, and that the next hop is theirs, in one glance. It replaces the old sidebar-portfolio layout and avoids the terminal costume that most network portfolios wear.

Hop 7 (netops-intent-lab) is opened under the band. Its result, 9/9 faults caught by the validator against 1/9 for a ping test, is the biggest thing on the page after the name. Its known limit sits right below it. Everything else (the project table, each hop in detail, skills, contact) is plain and quiet.

The ultramarine band carries white type, a white route line and numbered hop rings. Below the band the ground is white (light) or deep navy (dark). Dark mode follows the visitor's system.

**Key Characteristics:**
- One ultramarine band at the top: name, photo, two buttons, the nine-hop line.
- Hop 7 opened below the band, with 9/9 at 132px.
- Amber appears in two places only: the Download CV button and hop 9.
- Heavy Hanken Grotesk type; Martian Mono only inside hop number rings.
- Flat: no shadows except the halo ring on the current hop.

## Colors

Ultramarine and white, with one warm signal colour kept for the visitor's next step.

### Primary
- **Ultramarine band** (#2234c4 light, #1b2aa0 dark): the header band and the route strip. Also the favicon and `theme-color`.
- **Deep band** (#18258f light, #121c73 dark): fill of the hop 9 ring on the band.
- **On-band text** (#dfe3ff): role line and strip dates on the band (7.0:1 on #2234c4).
- **Accent** (#2234c4 light, #a3adff dark): links, 9/9, filled hop rings below the band, the vertical route line, the default focus ring.

### Secondary
- **Amber** (#ffb000): the Download CV button fill (ink text on it, 9.6:1) and hop 9 on the band (4.9:1 on #2234c4).
- **Amber on light ground** (ring border #b77d00, text #7a5300, fill #fff7e0 light; #ffb000 on #30250a dark): hop 9 in the phone list and in the detail list. Plain #ffb000 is only 1.8:1 on white, so it is never used as text or a graphic on a white ground.
- **Warn** (#b77d00 light, #ffb000 dark): only the small warning icon in the Known limit box (3.5:1 on white).

### Neutral
- **Ground** (#ffffff light, #0b1029 dark) and **Wash** (#f2f4fb light, #121a3d dark): wash is for the hop 7 section, contact and footer.
- **Ink** (#10163a light, #e9ecff dark) and **Muted** (#4d5577 light, #b0b7da dark).
- **Weak** (#6a7090 light, #9097bb dark): only the 1/9 figure, which is very large text.
- **Rule** (#d9ddec light, #2a3363 dark): table rows, section borders, panels.
- **Chip** (#e6e9f8 on #26306b light; #1d2654 on #c9cffa dark): tags.
- **Finding line** (#9aa0b8 light, #5a6290 dark): outline of the Known limit box. It is decoration; the text carries the meaning.
- **Selection** (#c9d0ff light, #3a47b8 dark) with ink text.

### Named Rules
**The Next Hop Rule.** Amber belongs to the visitor's next step: the Download CV button and hop 9 ("Your PFE"). Nothing else is amber except the small warning icon in the Known limit box. Focus rings, selection, borders and highlights are never amber.

**The White On The Band Rule.** On the band, text, the route line, ring borders and the focus ring are white (#fff) or on-band (#dfe3ff). The only exception is hop 9 in amber. When the strip leaves the band (phone list), its focus ring switches back to the accent, because white is invisible on a white ground.

## Typography

**Sans:** Hanken Grotesk (variable, 100 to 900), self-hosted in `fonts/` as WOFF2 (latin and latin-ext), with `font-display: swap`. A local "Hanken Fallback" (Arial / Liberation Sans / Helvetica with `size-adjust: 98%`, ascent 100%, descent 26%) matches its metrics so the swap does not shift the layout. Heavy weights (800 to 900) do the display work.

**Mono:** Martian Mono 500, self-hosted, used only for hop numbers (the `.num` class: rings in the strip, the detail list and the table), with tabular figures. The direction brief also allowed it for figures; the build kept figures like 9/9 in Hanken Grotesk, and that is the rule now.

### Hierarchy
- **Name** (900, 56px, line-height 1, -0.025em; 30px on phones): the h1 in the band.
- **Result big** (900, 132px, line-height 0.82, -0.04em, accent; 88px on phones): "9/9".
- **Result small** (900, 64px, -0.03em, weak; 44px on phones): "1/9".
- **Headline** (900, 34px, -0.015em, balanced wrap; 24px on phones): the hop 7 title.
- **Section** (900, 30px, -0.01em; 24px on phones): section h2s.
- **Title** (800, 24px; 21px on phones): each hop's h3.
- **Body** (400, 17px, line-height 1.6; 16px on phones): paragraphs, 58 to 70ch wide.
- **Label** (700, 14px): table headers, score labels, tags.
- **Hop number** (Martian Mono 500, 14px in band rings, 12px in table rings, 11px in phone rings).

## Layout

One page, max width 1240px, 40px side gutters (16px on phones). Sections are separated by 56px of padding (36px on phones) and 1px rules.

**Desktop (above 1100px).** The band holds the photo (88px circle, 3px white border), name, role line, and the two pill buttons on the right. Under it, a horizontal strip: nine hops in a 9-column grid on one white 4px line. Hop 7 is the "here" ring (larger, white, with a halo). Hop 9 is dashed amber. Under the band, hop 7 is opened on the wash: title, date line, the question and links on the left; 9/9 beside 1/9, the one-sentence result, four facts (16 nodes, 100 checks ~12 s, ~70 s, 3 bugs) and the Known limit box on the right.

**1100px and below.** Strip dates are hidden; hop names drop to 13px.

**980px and below.** Hop 7 becomes one column. Its links move after the result (flex `order`), so 9/9 comes before them. Skills and contact become one column. Hops in the detail list put the date above the title.

**760px and below (phones).** The band shrinks: 60px photo, 30px name, both buttons full width side by side. The `.top` wrapper is a flex column, and `order` moves the route strip below the hop 7 section. So the first screen shows photo, name, both buttons, and 9/9 vs 1/9. The strip then becomes a vertical list on the white ground, with the heading "The route so far", a 4px accent line, 30px rings, and each hop's name and date. Rows are at least 48px tall.

**All projects at a glance.** A plain table after hop 7: Hop, Project, Date, Measured result. The hop number is the row ID: a 32px ring linking to that hop (hop 7 filled). The header row has a 2px ink bottom rule; body rows have 1px rules. On phones the Date column is hidden and the date folds under the project name.

**Each hop in detail.** An ordered list on a vertical 4px accent line: ring (50px column), date (170px column), body. Project hops have filled rings; other hops have outline rings. Hop 9 is dashed amber.

## Elevation & Depth

Flat. Depth comes from the band, the wash and 1px rules, not shadows.

**Shadow Vocabulary**
- Here halo (`0 0 0 6px rgba(255,255,255,.25)`): the hop 7 ring on the band.
- Detail halo (`0 0 0 5px` #d5daf6 light, #2a3363 dark): the hop 7 ring in the detail list.

No other shadows.

## Shapes

- Circles for every hop ring, the photo and the table hop numbers.
- Pills (25px radius) for the two band buttons. Chips (12px radius) for tags.
- Panels (12px radius, 1px rule border) for the side box under hop 3 and the diagram. The Known limit box uses 10px radius and a 1.5px border.
- The route line is 4px with 2px rounded ends, in white on the band and in the accent below it.

## Components

**Band buttons.** Two pills, 50px tall (48px on phones), weight 800, 2px border, with a small stroked SVG icon. Download CV is amber with ink text. Email me is outlined white. Both hover to white with deep-blue text. The "(PDF)" suffix hides on phones.

**Hop ring.** 46px circle, 4px border, Martian Mono number. On the band: band fill, white border. "Here" (hop 7): 58px, white fill, blue number, halo. "Next" (hop 9): dashed amber border, amber number, deep-band fill. Below the band: outline accent for non-project hops, filled accent for project hops.

**Known limit box.** A neutral box on the ground colour with ink text and a 1.5px grey outline. Its only colour is a small amber warning icon. It starts with "Known limit:" in bold. Max width 62ch.

**Tags.** Small chips, 14px weight 700, chip colours. Used for tools under each hop and in Skills.

**Topology diagram (signature).** Under hop 7 in the detail list. A white panel in both modes (it is a network diagram, standard style, white background). Two SVG versions are in the HTML, switched by a container query on the panel: the full diagram with hosts when the panel is 590px or wider, and a simplified one (no hosts, names inside nodes, max 420px wide) below that. Labels use Hanken Grotesk. Nodes and links are #0d1321; ISPs and the iBGP links and labels are #2234c4; sites are #f3f6fc areas; OSPF is a dashed area. Rendered labels stay at 11px or more at every width. Labels never cross links.

**Contact list.** Rows with a 1px rule above and below, at least 56px tall: label on the left, address in muted on the right (stacked on phones). Hover turns the row accent.

**Focus.** All links get a 3px outline with 3px offset: accent on white or navy ground, white on the band.

**Motion.** One load sequence on the band: the white line draws left to right (1.1s, `cubic-bezier(.16,1,.3,1)`), and each hop pops in (0.45s, 90ms apart). No other motion. It is off under `prefers-reduced-motion` (all animation and smooth scroll disabled) and off on the phone list.

## Do's and Don'ts

### Do:
- **Do** keep 9/9 vs 1/9 and the sentence "My validator caught all 9 injected faults; a ping test caught 1." in the first screen at 375px and 1440px.
- **Do** keep amber (#ffb000) for the Download CV button and hop 9 only, plus the small warning icon (#b77d00 light).
- **Do** use #b77d00 / #7a5300 instead of #ffb000 for amber on a white ground.
- **Do** put hop numbers in Martian Mono 500 and everything else in Hanken Grotesk.
- **Do** keep the topology diagram on a white panel in both modes, with labels at 11px or more that never cross links.
- **Do** check at 360px: no horizontal scroll, visible focus, alt text on the photo, reduced motion respected.
- **Do** put a date line under a heading when it needs context, not a label above it.

### Don't:
- **Don't** put eyebrow or kicker labels above headings.
- **Don't** use terminal clichés: prompts, blinking cursors, green-on-black, fake shell output.
- **Don't** use side-stripe borders (a thick coloured left border on boxes).
- **Don't** nest cards inside cards.
- **Don't** add self-ratings (skill bars, percentages, stars).
- **Don't** use amber for focus rings, selection, borders or highlights.
- **Don't** put white text on the dark-mode accent #a3adff, or #ffb000 on white.
- **Don't** add motion beyond the band's load sequence.

## Open improvements

Do these one at a time.

1. Add one real screenshot under hop 7: the validator output (100 checks passing) or the fault ledger table.
2. Write the About text (the hop 2 and hop 3 sentences and the "Each hop in detail" lede) in Oussema's own words; Claude only fixes grammar.
3. Add `sitemap.xml` and `robots.txt`.
4. Consider a one-sentence, honest note on how AI was used, in the footer.

Done: self-hosted fonts (Hanken Grotesk and Martian Mono in `fonts/`); social meta (`og:title`, `og:description`, `og:image`, canonical, `theme-color`).
