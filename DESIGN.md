---
name: Oussema Neffati portfolio
description: One-page portfolio in graphite and cyan. A point-of-view headline from netops-intent-lab, verifiable certifications, and five case studies with a result line each.
colors:
  bg: "#f4f5f7"
  bg-dark: "#15171b"
  raised: "#ffffff"
  raised-dark: "#1c1f24"
  rule: "#d6dae1"
  rule-dark: "#2c3038"
  ink: "#14161a"
  ink-dark: "#e7e9ec"
  muted: "#4b525e"
  muted-dark: "#a4abb6"
  cyan: "#00708a"
  cyan-dark: "#3fcbe2"
  cyan-fill: "#007f9c"
  cyan-fill-dark: "#3fcbe2"
  on-cyan: "#ffffff"
  on-cyan-dark: "#0e1a1d"
  cyan-wash: "#e2f4f8"
  cyan-wash-dark: "#15292e"
  diagram-ink: "#0d1321"
  diagram-accent: "#00708a"
  diagram-site: "#f2f6f8"
typography:
  headline:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "72px"
    fontWeight: 900
    lineHeight: 1.02
    letterSpacing: "-0.03em"
  headline-phone:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "36px"
    fontWeight: 900
    lineHeight: 1.02
  contact-title:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "56px"
    fontWeight: 900
    lineHeight: 1.05
    letterSpacing: "-0.025em"
  contact-title-phone:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "34px"
    fontWeight: 900
  section:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "32px"
    fontWeight: 900
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  lead-case-title:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "30px"
    fontWeight: 800
    lineHeight: 1.2
  section-phone:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "26px"
    fontWeight: 900
  case-title:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: 1.2
  name:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 800
    lineHeight: 1.25
  result:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 800
    lineHeight: 1.35
  result-phone:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 800
  body:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  body-small:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
  meta:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 500
  meta-small:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
  case-id:
    fontFamily: "Martian Mono, ui-monospace, monospace"
    fontSize: "13px"
    fontWeight: 500
    letterSpacing: "0.02em"
rounded:
  photo: "18px"
  photo-phone: "14px"
  panel: "12px"
  control: "10px"
  focus: "4px"
  trace: "2px"
  dot: "50%"
spacing:
  gutter: "40px"
  gutter-phone: "18px"
  section: "72px"
  section-phone: "48px"
  max-width: "1200px"
components:
  button-cv:
    backgroundColor: "{colors.cyan-fill}"
    textColor: "{colors.on-cyan}"
    rounded: "{rounded.control}"
    padding: "0 22px"
    height: "50px"
  button-mail:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0 22px"
    height: "50px"
  button-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.bg}"
  result-line:
    backgroundColor: "{colors.cyan-wash}"
    textColor: "{colors.ink}"
    typography: "{typography.result}"
    rounded: "{rounded.control}"
    padding: "14px 18px"
  known-limit:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "12px 16px"
  diagram-panel:
    backgroundColor: "#ffffff"
    rounded: "{rounded.panel}"
    width: "820px"
---

# Design System: Oussema Neffati portfolio

Read this before any visual change. Update it when a design decision changes. All values come from the shipped `index.html` (December 2026 rebuild). Light values are in the frontmatter; `-dark` slugs are the dark-mode values. Each colour is one `light-dark()` custom property, and the page follows the visitor's system setting.

## Overview

**Creative North Star: "Proof first"**

A recruiter should leave with one sentence: ping caught 1 of 9 faults, Oussema's validator caught all 9. The page says it in the hero as a point-of-view headline, then backs it with evidence: certifications that can be checked, and five case studies that each end in a measured result.

The ground is graphite in dark mode and a cool near-white in light mode. Cyan is the one accent: links, numbers inside result lines, the case IDs, the CV button and the single line drawn under the headline. The portrait is large beside the headline on desktop.

**Key characteristics:**
- Hero: name, headline at up to 72px, one supporting sentence, a short cyan line, Download CV and Email me. Large portrait on the right.
- Certifications as a grouped list with "Verify" links, on a raised band. No badge images.
- Case studies CS-01 to CS-05 as rows, not cards: ID and date, problem and what I did, result line, link.
- Experience and education side by side; contact "Next hop: your team."
- Flat. No shadows anywhere.

## Colors

Graphite and one cool cyan. Cyan is used on purpose, never as decoration.

### Primary
- **Cyan** (#00708a light, #3fcbe2 dark): links, case IDs, numbers inside result lines, the focus ring, the iBGP links and ISP nodes in the diagram. #00708a is 5.2:1 on the light ground.
- **Cyan fill** (#007f9c light, #3fcbe2 dark): the Download CV button, the headline line and the "in progress" dot. Button text is white in light mode (4.65:1) and #0e1a1d in dark mode (9.2:1).
- **Cyan wash** (#e2f4f8 light, #15292e dark): the background of result lines and of text selection.

### Neutral
- **Ground** (#f4f5f7 light, #15171b dark) and **Raised** (#ffffff light, #1c1f24 dark). Raised is for the certification band and the contact section.
- **Ink** (#14161a light, #e7e9ec dark) and **Muted** (#4b525e light, #a4abb6 dark). Muted is at least 7.1:1 on both grounds.
- **Rule** (#d6dae1 light, #2c3038 dark): row rules, section borders, the Known limit outline, the diagram border.

### Named rules
**The One Accent Rule.** Cyan is the only colour besides graphite and ink. No second accent, no gradients, no glow.

**The Number Rule.** Inside a result line, only the measured numbers (9/9, 1/9, 4, 6, 9, 8, 3) are cyan. The words stay ink.

## Typography

**Sans:** Hanken Grotesk (variable, 100 to 900), self-hosted in `fonts/` as WOFF2 (latin and latin-ext), `font-display: swap`. A local "Hanken Fallback" (Arial / Liberation Sans / Helvetica with `size-adjust: 98%`) matches its metrics so the swap does not shift the layout.

**Mono:** Martian Mono 500, self-hosted, used only for the case IDs (CS-01 to CS-05). They are real identifiers, so mono fits them; nothing else is mono.

### Hierarchy
- **Headline** (900, `clamp(36px, 5.4vw, 72px)`, line-height 1.02, -0.03em, balanced wrap): the point-of-view line. It is an h2; the h1 is the name above it.
- **Contact title** (900, `clamp(34px, 4.4vw, 56px)`, -0.025em): "Next hop: your team."
- **Section** (900, 32px, -0.015em; 26px on phones): section h2s.
- **Case title** (800, 24px; 30px for CS-01; 22px for both on phones).
- **Name** (800, 22px): the h1 beside or above the headline.
- **Result line** (800, 20px; 24px for CS-01; 18px on phones).
- **Experience / education titles** (800, 20px).
- **Body** (400, 17px, line-height 1.6; 16px on phones), paragraphs at most 60 to 62ch wide.
- **Meta** (15px): dates and "No public repository". 14px for certification issuer and date lines and the footer.
- **Case ID** (Martian Mono 500, 13px to 14px, +0.02em).

## Layout

One page, max width 1200px, 40px side gutters (18px on phones). Sections have 72px vertical padding (48px on phones) and a 1px rule on top. The order: hero, certifications, case studies, experience and education, contact, footer.

**Hero (desktop).** Two columns (1.35fr and 1fr, 56px gap): name and role, headline, one sentence, the cyan line, two buttons; the portrait on the right, square, up to 440px, 18px radius.

**Hero (700px and below).** The left column's wrapper becomes `display: contents`, so the portrait (112px, 14px radius) sits beside the name in the first row, and the headline, sentence, line and buttons run full width below. Both buttons share one row. At 375px the first screen shows the portrait, name, headline, sentence and both buttons.

**Certifications.** A raised band. Three groups in columns (0.8fr, 1.2fr, 1.6fr): In progress, Cisco Networking Academy, Short courses. Each row: name in bold, issuer and date in muted below, "Verify" on the right. Two columns at 980px (short courses span both), one column on phones.

**Case studies.** An ordered list of rows with 1px rules. Desktop: three columns (150px for ID and date, the problem and what I did, then the result line, the Known limit for CS-01 and the repository link). CS-01 also holds the topology diagram across the last two columns. At 980px the result moves under the text; on phones the ID and date sit on one line above the title.

**Experience and education.** Two columns of rows with 1px rules; one column at 980px.

**Contact.** A raised section: "Next hop: your team." and the contact text on the left; Email, LinkedIn, GitHub, CV and Location rows on the right, at least 58px tall. One column at 980px; label above value on phones.

## Elevation & Depth

Flat. Depth comes from the ground and raised colours and 1px rules. No shadows.

## Shapes

- Portrait: square, 18px radius (14px on phones).
- Buttons, result lines and the Known limit box: 10px radius.
- Diagram panel: 12px radius.
- The "in progress" dot is a circle; the headline line has 2px rounded ends.

## Components

**Buttons.** 50px tall, 10px radius, weight 800, 2px cyan border, an 18px stroked icon. Download CV is filled cyan; Email me is outlined with ink text. Both turn ink with ground-coloured text on hover. On phones they share one row equally.

**Credential row.** Name (700, 16px), issuer and date (muted, 14px), and a "Verify" link with the credential name in a visually hidden span so screen readers hear "Verify CyberOps Associate". Links must be the public URL (Credly `credly.com/badges/<id>`, Coursera `/verify/`), checked logged-out. Items without a public link (CCNA in progress, Networking Basics) have no link.

**Case row.** ID (mono, cyan) and date; title; "Problem." and "What I did." as bold run-in labels; result line on the cyan wash; link named after the repository ("netops-intent-lab on GitHub"), or "No public repository" in muted.

**Known limit.** Under the CS-01 result: ink text, a 1.5px rule outline, 10px radius, starting with "Known limit:" in bold.

**Topology diagram (signature).** In CS-01. A white panel in both modes (a network diagram, standard style, white background). Two SVG versions switched by a container query on the panel: the full diagram with hosts at 590px or wider, a simplified one (max 420px wide) below. Nodes and links #0d1321; ISPs and iBGP in #00708a; sites are #f2f6f8 areas; OSPF is a dashed area. Labels at 11px or more at every width and never cross links.

**My lines.** The case-study Problem lines, the Lieutenant sentence and the contact text are Oussema's own words. They live in `content/my-lines.md` and are copied into elements marked `data-line="…"` by `python3 scripts/my-lines.py --write`. Don't edit them in `index.html`.

**Focus.** All links and buttons get a 3px cyan outline with a 3px offset.

**Motion.** One moment only: the cyan line under the headline draws from 0 to 220px on load (1.2s, `cubic-bezier(.16,1,.3,1)`, 0.2s delay). Under `prefers-reduced-motion` it is drawn at full length with no animation, and smooth scrolling is off.

## Hidden: Notes

A Notes section (short write-ups from the lab) is planned but hidden until Oussema writes the posts. No placeholders on the live site. When the first post exists, add it as a section between education and contact: a heading "Notes", then one row per post (date, title as the link, one-line summary), using the same 1px-rule rows as the case studies.

## Do's and Don'ts

### Do:
- **Do** keep the headline, both buttons and the portrait in the first screen at 375px and 1440px.
- **Do** end every case study with a measured result line, and keep CS-01's Known limit.
- **Do** keep cyan for links, numbers, IDs, the CV button, the focus ring and the headline line only.
- **Do** keep the topology diagram on a white panel in both modes.
- **Do** check at 360px: no horizontal scroll, visible focus, alt text on the photo, reduced motion respected.
- **Do** check every Verify link logged-out before adding it.

### Don't:
- **Don't** add badge images or logo walls for certifications.
- **Don't** add skill percentages, bars or self-ratings, or present tools as projects.
- **Don't** put eyebrow labels above headings, or use all-caps labels.
- **Don't** add shadows, gradients, glows or a second accent colour.
- **Don't** add motion beyond the headline line.
- **Don't** nest cards: case studies and credentials are rows, not cards.
- **Don't** write the Notes posts, the Problem lines, the Lieutenant sentence or the contact text for Oussema.

## Open improvements

Do these one at a time.

1. Add the Notes section when the first post is written.
2. Add one real screenshot to CS-01: the validator output (100 checks passing) or the fault ledger table.
3. Consider bringing back a compact skills list; the rebuild dropped the skill tags and the software coursework table.
4. Add `sitemap.xml` and `robots.txt`.
