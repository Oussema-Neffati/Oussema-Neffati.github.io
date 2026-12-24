# My lines

These are Oussema's own lines on the site (Problem lines, the Lieutenant sentence, the contact text, the section headings and the topology caption). Claude wrote the first drafts below; Oussema rewrites them.
This file is the source: after editing, run `python3 scripts/my-lines.py --write` to copy the text into `index.html`,
and `python3 scripts/my-lines.py` to check that the two match.

Rules: one paragraph per entry, plain text (no HTML, no Markdown). Keep the `## id` headings as they are;
each one matches a `data-line="id"` element in `index.html`.

Alternatives (kept here, not on the site; the checker ignores everything above the first `##` entry):
- Hero headline, earlier version: "Ping caught 1 of 9 faults. My validator caught all 9."

## cs01-problem
A ping test can pass while routing, redundancy or gateways are broken. I wanted a way to prove a network matches its design.

## cs02-problem
Monitoring and incident response need a segmented network and tools that work together.

## cs03-problem
Secrets, vulnerable images and exposed ports should stop a deployment before it ships.

## cs04-problem
Practise the full CCNA scope on one realistic network, then break it on purpose.

## cs05-problem
Know what an attack looks like on the wire before choosing a defence.

## lieutenant-duty
Accountable for my team's discipline, safety and results.

## lieutenant
Structured problem-solving and clear documentation.

## contact
I'm looking for a 6-month PFE from January 2027, in network infrastructure, automation, monitoring or network security. If you have a subject in that area, send me a packet.

## topo-caption
netops-intent-lab, Oct–Nov 2026. The 16-node network I built from one YAML file and broke on purpose, nine times.

## cs-heading
Five projects, each with a measured result.

## xp-heading
An MSSP internship and two years as an officer.

## edu-heading
Where I learned it, and courses you can verify.

## skills-heading
What I work with.

## hero-headline-1
Ping says it's up.

## hero-headline-2
That doesn't mean it's right.
