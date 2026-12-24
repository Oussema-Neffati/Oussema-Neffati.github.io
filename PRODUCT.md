# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Recruiters and engineers at Tunisian network and security integrators and operators. They open the link from a CV, email or LinkedIn and decide in under a minute whether to talk to the candidate. Some are HR generalists, some are network engineers who will judge the technical detail.

## Product Purpose
Personal one-page portfolio of Oussema Neffati, network and security engineering student at ESPRIT (Tunis). Goal: a 6-month PFE internship starting January 2027, in network infrastructure, automation, monitoring or network security. The visitor's main action is to download the CV or send an email. Success: in under a minute the visitor knows who Oussema is, has seen netops-intent-lab and its real result, and knows how to send an email or get the CV.

## Positioning
Routing and security together: a network-automation lab that builds a two-site network as code and proves it with a validator, plus security work (the NEXT CONSULT MSSP internship, the SOC incident response lab). A former military officer, bringing discipline and structured troubleshooting. Lead with netops-intent-lab; the other projects and the internship are support.

## Operating Context
Visitors arrive from a CV, LinkedIn or an email, on a laptop at work or on a phone. They compare several candidates. Engineers may open the GitHub repos; HR mostly wants the CV and contact details.

## Capabilities and Constraints
- Static HTML, CSS and a little vanilla JS, no framework or build step. Hosted on GitHub Pages.
- English now; a French version may come later, so keep wording simple and the layout ready for longer French text.
- Must work at 360px with no horizontal scroll, visible keyboard focus, reduced motion respected.
- No phone number on the page.

## Brand Commitments
- Tone: a confident student, not an expert. No claims like "I architect enterprise networks". Python and Ansible are "working knowledge". CCNA is "in preparation" until confirmed passed.
- Show results and limits honestly (the validator checks control-plane state and pings, not the forwarding path of every flow).
- Portrait is large in the hero on desktop (up to about 440px), beside the point-of-view headline. On phones it shrinks to about 112px next to the name so the headline and both buttons stay in the first screen.

## Evidence on Hand
- netops-intent-lab (Oct–Nov 2026), v2 numbers only: 16 nodes (Containerlab + FRR), 100 checks in about 12 s, about 70 s from empty to validated network, 9/9 injected faults caught by the validator vs 1/9 for ping-only, 3 real design bugs found. Repo: github.com/Oussema-Neffati/netops-intent-lab. Never use the v1 numbers.
- Other projects: DevSecOps CI/CD pipeline (Nov 2026), CCNA master lab (Sept 2026), SOC incident response environment (May 2026).
- NEXT CONSULT network & security engineering internship, Jul–Aug 2026: technical design of an open-source MSSP architecture.
- `photo.jpg` (480×480 portrait), `Oussema-Neffati-CV.pdf`.
- Facts must come from the CV, the GitHub repos, or facts confirmed by Oussema (listed in AGENTS.md). No testimonials exist; do not invent any.

## Product Principles
1. Proof over claims: show the lab and its measured result before describing skills.
2. Honest limits are part of the proof.
3. One minute is the budget: the CV and email are always one step away.
4. Routing and security together is the story; netops-intent-lab leads, the rest supports it.
