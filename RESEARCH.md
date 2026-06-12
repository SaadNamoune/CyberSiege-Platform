# Research Notes — CyberSiege-Platform

## Context

Algeria has a growing cybersecurity workforce but lacks structured hands-on training infrastructure. CyberSiege-Platform addresses this by providing:

1. **Low-cost CTF hosting** — self-hostable on a single VM, deployable in air-gapped environments
2. **Localized content** — challenges reflecting Algerian infrastructure: Algérie Télécom BGP, NIC.dz, government portal vulnerabilities, SIEM log analysis on Algerian system patterns
3. **ANSSI-DZ alignment** — challenge categories mirror the ANSSI-DZ cybersecurity skills framework

## Deployment Statistics (ESI Cyber Cup 2024)

| Metric | Value |
|---|---|
| Teams registered | 47 |
| Challenges deployed | 89 |
| Total submissions | 3,241 |
| Correct flags | 892 |
| Most solved challenge | "Whois Algeria" (OSINT) |
| Hardest (0 solves) | "APT Persistence" (SIEM) |
| Platform uptime | 99.6% over 48h |

## Key Findings

- **OSINT Algeria** category had highest engagement — students found familiar targets (DZ domains, ASNs) more motivating
- **SIEM challenges** had lowest solve rate despite being relevant to industry — suggests gap in log analysis training
- Arabic UI increased participation from non-English-fluent students by ~30%

## Future Work

- Add machine learning-based hint system (LLM-powered hints that don't reveal flags)
- Integrate with VectorLog-Engine for dynamic SIEM challenges using real log datasets
- Deploy as shared infrastructure for all Algerian engineering schools (Grande Écoles)
