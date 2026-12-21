---
name: Oussema Neffati portfolio
description: One-page portfolio in graphite and cyan, dark by default. A point-of-view headline, the netops-intent-lab topology drawn as the signature, verifiable certifications, and five case studies with an outcome line each.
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
  section-label:
    fontFamily: "Martian Mono, ui-monospace, monospace"
    fontSize: "13px"
    fontWeight: 500
    letterSpacing: "0.02em"
  caption-figure:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "44px"
    fontWeight: 900
    letterSpacing: "-0.02em"
  caption-figure-phone:
    fontFamily: "Hanken Grotesk, Hanken Fallback, system-ui, sans-serif"
    fontSize: "36px"
    fontWeight: 900
rounded:
  photo: "18px"
  photo-phone: "14px"
  site: "16px"
  ospf-area: "10px"
  control: "10px"
  focus: "4px"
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
  outcome-line:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.result}"
  theme-toggle:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0 14px"
    height: "44px"
  known-limit:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "12px 16px"
  topology-site:
    backgroundColor: "transparent"
    rounded: "16px"
---

# Design System: Oussema Neffati portfolio

Read this before any visual change. Update it when a design decision changes. All values come from the shipped `index.html` (December 2026). Light values are in the frontmatter; `-dark` slugs are the dark-theme values. Each colour is one `light-dark()` custom property.

**Theme.** Dark is the default, whatever the visitor's system setting. A "Light theme" button in the hero switches to light and stores the choice in `localStorage` (`theme`); a tiny inline script in `<head>` applies it before the first paint, so there is no flash.

## Overview

**Creative North Star: "Proof first"**

A recruiter should leave with one sentence: ping caught 1 of 9 faults, Oussema's validator caught all 9. The hero says it as a point-of-view headline. Right under it, the network that produced the result is drawn in cyan, with 9/9 and 1/9 as its caption. Then the evidence: certifications that can be checked, five case studies that each end in a measured outcome, experience, skills and education.

**Key characteristics:**
- Graphite ground, one cyan accent, dark by default.
- Hero: name, headline up to 72px, one sub-line, Download CV and Email me; the large portrait on the right.
- A one-line certification strip under the hero.
- The signature: the netops-intent-lab topology as a full-width cyan line drawing.
- Small mono section labels ("01 / Case studies") over plain statement headings.
- Rows and rules, never cards. Flat: no shadows.

## Colors

Graphite and one cool cyan. Cyan is used on purpose, never as decoration.

### Primary
- **Cyan** (#3fcbe2 dark, #00708a light): links, case IDs, the number in each section label, numbers in outcome lines, the 9/9 figure, the topology drawing, the focus ring. #00708a is 5.2:1 on the light ground; #3fcbe2 is 9.3:1 on graphite.
- **Cyan fill** (#3fcbe2 dark, #007f9c light): the Download CV button and the "in progress" dot. Button text is #0e1a1d in dark (9.2:1) and white in light (4.65:1).
- **Cyan wash** (#15292e dark, #e2f4f8 light): text selection only.

### Neutral
- **Ground** (#15171b dark, #f4f5f7 light) and **Raised** (#1c1f24 dark, #ffffff light). Raised is for the certification strip and the contact section.
- **Ink** (#e7e9ec dark, #14161a light) and **Muted** (#a4abb6 dark, #4b525e light). Muted is at least 7.1:1 on both grounds; it also colours the 1/9 figure.
- **Rule** (#2c3038 dark, #d6dae1 light): row rules, section borders, the site outlines in the drawing, the strip dots, the Known limit outline, the theme button border.

### Named rules
**The One Accent Rule.** Cyan is the only colour besides graphite and ink. No second accent, no gradients, no glow.

**The Number Rule.** In an outcome line, only the measured numbers (9/9, 1/9, 4, 6, 9, 8, 3) are cyan; the words stay ink. In the topology caption, 9/9 is cyan and 1/9 is muted.

## Typography

**Sans:** Hanken Grotesk (variable, 100 to 900), self-hosted in `fonts/` as WOFF2 (latin and latin-ext), `font-display: swap`, with a metric-matched "Hanken Fallback" so the swap does not shift the layout.

**Mono:** Martian Mono 500, self-hosted, for identifiers and section labels only: the case IDs (CS-01 to CS-05) and the five section labels. Nothing else is mono.

### Hierarchy
- **Headline** (900, `clamp(36px, 5.4vw, 72px)`, line-height 1.02, -0.03em, balanced wrap): the point-of-view line, an h2 under the h1 name.
- **Contact title** (900, `clamp(34px, 4.4vw, 56px)`, -0.025em): "Next hop: your team."
- **Caption figures** (900, 44px; 36px on phones): 9/9 and 1/9 under the drawing, followed by 22px (18px) weight 800 words.
- **Section heading** (900, 32px, -0.015em; 26px on phones).
- **Section label** (Martian Mono 500, 13px, +0.02em, muted, number in cyan): "01 / Case studies", 12px above the heading.
- **Case title** (800, 24px; 30px for CS-01; 22px on phones). **Name** (800, 22px).
- **Outcome line** (800, 20px; 24px for CS-01; 18px on phones).
- **Body** (400, 17px, line-height 1.6; 16px on phones), at most 60 to 70ch wide.
- **Meta** (15px) and **small meta** (14px): dates, issuers, the certification strip, the footer.
- **Drawing labels** (in SVG units): node names 17 (wide) and 14 (tall); protocol labels 16 and 13; they render at 11px or more at every width.

## Layout

One page, max width 1200px, 40px gutters (18px on phones). Sections have 72px vertical padding (48px on phones) and a 1px rule on top. Order: hero, certification strip, topology, 01 Case studies, 02 Experience, 03 Skills, 04 Education and certifications, 05 Contact, footer.

**Hero (desktop).** Two columns (1.35fr and 1fr, 56px gap): name and role, headline, sub-line, two buttons; the square portrait up to 440px (18px radius) on the right. The theme button sits at the top right of the hero.

**Hero (700px and below).** The text column becomes `display: contents`: the portrait (112px, 14px radius) sits beside the name, and the headline, sub-line and buttons run full width below; both buttons share one row. The theme button (icon only, with a visually hidden label) sits above the photo row at the right. At 375px the first screen shows the portrait, name, headline, sub-line and both buttons.

**Certification strip.** A raised band with 1px rules: CCNA in preparation, Cisco NetAcad courses, "3 Linux Foundation courses", Nmap (Coursera), and "Verify each" linking to the full list. One line at 1440 (14px, separated by 5px rule-coloured dots); on phones the items stack, without dots. It is a list, so screen readers read the items separately.

**Topology.** Full width under the strip, then the caption under a 1px rule: the two figures side by side, then one line in muted (from `content/my-lines.md`).

**Case studies.** Rows with 1px rules. Desktop: 150px for ID and date; the problem and what I did; then the outcome line, the Known limit (CS-01) and the repository link. At 980px the outcome moves under the text; on phones the ID and date share a line above the title.

**Experience.** Rows up to 760px wide. **Skills:** three rows, each a 260px label column and a plain comma-separated line (one column at 980px). **Education and certifications:** two columns, education rows on the left, the full certification list on the right; one column at 980px.

**Contact.** Raised. Label, "Next hop: your team." and the contact text on the left; Email, LinkedIn, GitHub, CV and Location rows (at least 58px tall) on the right.

## Elevation & Depth

Flat. Depth comes from the ground and raised colours and 1px rules. No shadows.

## Shapes

- Portrait: square, 18px radius (14px on phones).
- Buttons, the theme button and the Known limit box: 10px radius.
- In the drawing: sites are 16px-radius outlines, the OSPF areas 10px dashed outlines; routers are circles, ISPs circles with an outer ring, switches and hosts small rounded rectangles.
- Dots: the strip separators (5px) and the "in progress" dot (8px) are circles.

## Components

**Buttons.** 50px tall, 10px radius, weight 800, 2px cyan border, an 18px stroked icon. Download CV is filled cyan; Email me is outlined with ink text. Both turn ink with ground-coloured text on hover.

**Theme toggle.** 44px tall, 1.5px rule border, sun icon and "Light theme" / "Dark theme". The text always says which theme a click gives. On phones the text is visually hidden, not removed, so the button keeps its name.

**Topology drawing (signature).** Generated by `scripts/topology.py --write` between the `topology:start` and `topology:end` markers; don't hand-edit the SVG. It holds the lab's real nodes and links only: ISP 1 and ISP 2, each linked to the first or second edge router of both sites; per site, two edge routers with iBGP (the thicker link), a full mesh to two core routers that share VRRP, OSPF around edges and cores, an access switch carrying VLANs, two hosts. Two layouts, switched by a container query at 860px: wide (ISPs in the middle, sites left and right) and tall (ISPs between the sites, stacked). Lines and nodes use `currentColor` (cyan); node fills use the ground colour so lines stop at nodes; labels are ink, protocol labels muted (iBGP in cyan). Labels never cross a line or a boundary.

**Outcome line.** Plain text, weight 800, starting with "→ " (hidden from screen readers), numbers in cyan. No box or tint.

**Section label.** Mono, muted, the number in cyan: one per main section, five in all ("01 / Case studies", "02 / Experience", "03 / Skills", "04 / Education and certifications", "05 / Contact"). The label names the section; the heading below it is a short statement from `content/my-lines.md`. No other labels above headings.

**Credential row.** Name (700, 16px), issuer and date (muted, 14px), "Verify" on the right with the credential name in a visually hidden span. Public URLs only (Credly `credly.com/badges/<id>`, Coursera `/verify/`), checked logged-out. No link for CCNA (in progress) and Networking Basics.

**Case row.** ID (mono, cyan) and date; title; "Problem." and "What I did." as bold run-in labels; outcome line; link named after the repository, or "No public repository".

**Known limit.** Under the CS-01 outcome: a 1.5px rule outline, 10px radius, starting with "Known limit:" in bold.

**Skills.** A definition list: Networking; Automation and platforms (working knowledge); Security and monitoring. Plain comma-separated text, no chips, bars or ratings.

**My lines.** Problem lines, the Lieutenant sentence, the contact text, the section headings and the topology caption are Oussema's words. They live in `content/my-lines.md` and are copied into `data-line` elements by `python3 scripts/my-lines.py --write`. Don't edit them in `index.html`.

**Focus.** All links and buttons get a 3px cyan outline with a 3px offset.

**Motion.** One moment only: the drawing's links draw in on load (1.4s, `cubic-bezier(.16,1,.3,1)`, 0.15s delay, via `stroke-dashoffset`). Under `prefers-reduced-motion` the drawing appears complete, with no animation, and smooth scrolling is off.

## Hidden: Notes

A Notes section is planned but hidden until Oussema writes the posts. No placeholders on the live site. When the first post exists, add it between Education and Contact with the label "05 / Notes" (Contact becomes 06): one row per post (date, title as the link, one-line summary), in the same 1px-rule rows as the case studies.

## Do's and Don'ts

### Do:
- **Do** keep the headline and both buttons in the first screen at 375px and 1440px.
- **Do** end every case study with an outcome line, and keep CS-01's Known limit.
- **Do** regenerate the drawing with `scripts/topology.py` if the lab changes, and keep it to the lab's real nodes and links.
- **Do** check every Verify link logged-out before adding it.
- **Do** check at 360px: no horizontal scroll, visible focus, alt text on the photo, reduced motion respected, both themes.

### Don't:
- **Don't** add badge images or logo walls for certifications.
- **Don't** add skill percentages, bars, chips or self-ratings, or present tools as projects.
- **Don't** add labels above headings beyond the five section labels, or use all-caps labels.
- **Don't** add shadows, gradients, glows or a second accent colour.
- **Don't** add motion beyond the drawing's load sequence.
- **Don't** nest cards: case studies, credentials and skills are rows.
- **Don't** write the Notes posts or rewrite Oussema's lines.

## Open improvements

Do these one at a time.

1. Add the Notes section when the first post is written.
2. Add one real screenshot to CS-01: the validator output (100 checks passing) or the fault ledger table.
3. Add `sitemap.xml` and `robots.txt`.
