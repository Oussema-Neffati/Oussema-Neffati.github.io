# Projects: public GitHub repositories

Source: `gh repo list Oussema-Neffati --visibility=public --limit 50`, run on 2026-12-20 (10 public repos), plus each repo's README.
Where a repo has no README, the sentence uses only its GitHub description and its file tree, and says so.
Each sentence uses only facts stated in the repo.

## Tier 1: Network and security

### netops-intent-lab
- Builds a redundant two-site network (16 nodes: 10 FRRouting routers, 2 access switches, 4 hosts) from one YAML intent file with Ansible and Containerlab. A Python validator then runs 100 checks in about 12 s and caught all 9 injected CCNA-level faults; a ping-only check caught 1.
- URL: https://github.com/Oussema-Neffati/netops-intent-lab
- Language: Python. Updated: 2026-11-10
- GitHub description: "Intent-based network automation lab: Containerlab + FRRouting, Ansible deployment from a YAML source of truth, Python validator tested against 9 faults." It matches the README.

### ccna-master-lab
- A Cisco Packet Tracer lab of a two-office enterprise, with 17 devices, 6 VLANs and 7 OSPF routers, built in 11 phases:
  - VLANs and trunks, Rapid PVST+, LACP and HSRP;
  - OSPFv2 and ACLs;
  - port security, DHCP snooping and DAI;
  - NAT and other IP services;
  - 8 troubleshooting scenarios.

  Automation (RESTCONF, NETCONF, Python, Ansible) is documented as concepts only, not implemented.
- URL: https://github.com/Oussema-Neffati/ccna-master-lab
- Language: none detected (docs and Packet Tracer). Updated: 2026-10-19
- GitHub description: "End-to-end CCNA master lab: enterprise two-office topology with VLANs, STP, OSPF, ACLs, security, and automation." **Flag 1.**

### network-security-lab
- A coursework lab (TP1) that reproduces three attacks from Kali Linux against Metasploitable, using Metasploit and Scapy: ARP spoofing, a TCP SYN flood and a Smurf attack. Each is analysed in Wireshark, with mitigations such as Dynamic ARP Inspection, SYN cookies and uRPF.
- URL: https://github.com/Oussema-Neffati/network-security-lab
- Language: none detected (docs and screenshots). Updated: 2026-04-10
- GitHub description matches the README and the `docs/` files (one step-by-step page per attack). It is not on the portfolio site yet.

### devsecops-student-management
- A Spring Boot REST API for students, departments and enrollments, built for the ESPRIT module "Labs: Cybersecurity and Coding", 2026/2027.
  - It runs through a 12-stage Jenkins pipeline with 4 blocking security gates (Gitleaks, the SonarQube quality gate, Trivy, Nmap) and an OWASP ZAP baseline scan (from the final project report, confirmed 2026-12-24).
  - It is deployed to a Minikube Kubernetes cluster and monitored with Prometheus and Grafana.
  - Trivy blocked a release with 9 critical CVEs: 7 fixed, 2 documented as accepted risks (final project report).
- URL: https://github.com/Oussema-Neffati/devsecops-student-management
- Language shown by GitHub: Python (the app is Java 21; see Flag 4). Updated: 2026-11-16
- GitHub description: "Spring Boot REST API delivered through a full DevSecOps pipeline: Gitleaks, SonarQube, Trivy, Nmap, OWASP ZAP, Kubernetes, Prometheus/Grafana". It matches the README. **See Flag 6**: the portfolio site's wording for this project does not match the README.

### SOC incident response lab
- **No public repository.** It is not in the public repo list, which matches the current site, where this project has no link. Its facts come only from the CV.

## Tier 2: Software coursework

### SpringBoot_Projet_Foyer
- A Spring Boot (Java) REST back end for managing a university residence. It has entities, repositories, services and REST controllers for universities, residences, blocks, rooms, students and reservations. No README; this sentence comes from the file tree.
- URL: https://github.com/Oussema-Neffati/SpringBoot_Projet_Foyer
- Language: Java. Updated: 2026-11-16
- GitHub description (French) describes an object-oriented case study of these entities, and the file tree matches it.

### JavaFX_MTE
- A JavaFX desktop app with user accounts:
  - login, sign-up and password reset;
  - Google sign-in;
  - a user profile and an admin dashboard;
  - citizen, employee and role models, plus a database helper class.

  No README; this sentence comes from the file tree.
- URL: https://github.com/Oussema-Neffati/JavaFX_MTE
- Language: Java. Updated: 2026-11-16
- GitHub description: "Municipal Service Management App – Une application JavaFX utilisant JDBC… gestion des utilisateurs, des demandes administratives, des réservations et du suivi des projets." **Flag 2.**

### Secondary-MTE-Project-repo
- Appears to be a second copy of JavaFX_MTE: same 51-file tree, same paths, no description and no README.
- URL: https://github.com/Oussema-Neffati/Secondary-MTE-Project-repo
- Language: Java. Updated: 2026-04-10. **Flag 3.**

### Airport-Management
- A C# (.NET 10.0) academic project for an airport, with domain classes for flights, passengers, planes, staff and travellers, and a console entry point.
- URL: https://github.com/Oussema-Neffati/Airport-Management
- Language: C#. Updated: 2026-04-10
- GitHub description matches the one-line README, and the `net10.0` target is confirmed in the `.csproj`.

### Parky-Oussema
- A small C program for parking reservations, in three files (`mainr.c`, `reservation.c`, `reservation.h`). No README.
- URL: https://github.com/Oussema-Neffati/Parky-Oussema
- Language: C. Updated: 2026-04-10
- GitHub description: "Application de gestions des parkings". It is accurate but broad: the code covers reservations only.

## Not a project

### Oussema-Neffati.github.io
- This portfolio's GitHub Pages repo. On GitHub it currently holds only a `CNAME` file and a one-line README, so the site in this folder had not been pushed yet (it has been since, tagged `v2-live`).
- URL: https://github.com/Oussema-Neffati/Oussema-Neffati.github.io
- **Flag 7.**

## Flags

1. **ccna-master-lab: the description overclaims "automation".** The README says automation is "documented and reviewed in Phase 10, not implemented — Packet Tracer has no runtime support for it." Suggested description: "…VLANs, Rapid PVST+, OSPF, ACLs and Layer 2 security, with automation concepts documented (not implemented)." The description also says "STP"; the lab uses Rapid PVST+.
2. **JavaFX_MTE: the description does not match the code.** It claims management of administrative requests, reservations and project tracking. The repo contains only user and account features (login, sign-up, password reset, Google sign-in, profile, admin dashboard); the only "reservation" files are two icon images. Suggested description: "JavaFX + JDBC desktop app (coursework): user accounts, login with Google sign-in, profile and admin dashboard for a municipal services project." If the other features live in a teammate's repo, say so instead.
3. **Secondary-MTE-Project-repo duplicates JavaFX_MTE** and has no description. Consider making it private or archiving it, so a reviewer doesn't see two identical repos.
4. **devsecops-student-management: GitHub lists the language as Python.** The application is Java 21 / Spring Boot; Python is only the report generator (`security/generate_report.py`). This comes from GitHub's language detection, not from your text. A `.gitattributes` linguist override would fix it if you care.
5. **netops-intent-lab: the README contradicts itself on the check count.** The results and check tables say 100 checks; the "Run it" section says `# 96 checks`. Fix the comment so a curious engineer doesn't spot it.
6. **Resolved on the site (commit 91d6eb6); the CV may still say "5 blocking security gates".** The site wording for devsecops-student-management did not match the README. The repo's own descriptions are fine.
   - **"5 blocking security gates":** the README marks only three tools as blocking: Gitleaks (pre-commit hook and CI), Trivy and Nmap. SonarQube "analyses" and OWASP ZAP is a "smoke test"; neither is described as blocking.
   - **"Jenkins pipeline on Kubernetes":** in the README, Jenkins runs on an Ubuntu VM and *deploys to* a Minikube cluster.

   Suggested site wording: "Jenkins pipeline with blocking secret, image and port-exposure gates (Gitleaks, Trivy, Nmap), plus SonarQube and OWASP ZAP; deploys to Kubernetes (Minikube)."

   **Update 2026-12-24:** the site now follows your final project report: a 12-stage pipeline with 4 blocking gates (Gitleaks, the SonarQube quality gate, Trivy, Nmap) and a ZAP baseline scan; Trivy blocked a release with 9 critical CVEs, 7 fixed and 2 documented as accepted risks. The README still describes 3 blocking tools; align it with the report so the repo and the site agree.
7. **Resolved (CNAME copied and pushed).** The live GitHub Pages repo had a `CNAME` but this folder did not. AGENTS.md says to add `CNAME` once the domain is claimed. Make sure pushing this site doesn't delete the remote `CNAME` (copy it here first).
8. **JavaFX_MTE and Secondary-MTE-Project-repo both commit `logs/auth.log` (8 KB each).** I did not open it. Check that it contains no real emails, passwords or tokens before recruiters browse these repos.
9. **Four repos have no README:** SpringBoot_Projet_Foyer, JavaFX_MTE, Secondary-MTE-Project-repo and Parky-Oussema. A three-line README (what, stack, course) would make them easier to judge.
