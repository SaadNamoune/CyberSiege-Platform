# CyberSiege-Platform

**Algerian Cybersecurity CTF Platform** — customized CTF competition framework for academic and professional security training, with Arabic/French localization, ESI Alger challenge packs, and SIEM integration.

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey)](https://flask.palletsprojects.com/)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![Docker](https://img.shields.io/badge/docker-ready-blue)](docker-compose.yml)

---

## Overview

CyberSiege-Platform is a fork of [CTFd](https://github.com/CTFd/CTFd) adapted for the Algerian cybersecurity education context:

- **Arabic/French bilingual UI** — full RTL support for Arabic interface
- **DZ Challenge Packs** — pre-built challenges targeting Algerian infrastructure patterns (Algérie Télécom BGP, DZ TLD, ANSSI-DZ compliance)
- **SIEM Integration** — participant activity streams to OpenSearch for analytics
- **ESI Alger CTF mode** — team-based competition mode used in national Cyber Cup events
- **Offline deployment** — runs fully air-gapped for government/military training environments

---

## Architecture

```
┌──────────────────────────────────────────────────────┐
│                  CyberSiege Platform                 │
│                                                      │
│  ┌─────────────┐   ┌──────────────┐   ┌──────────┐  │
│  │  Flask App  │──▶│   MariaDB    │   │  Redis   │  │
│  │  (Gunicorn) │   │  (Challenges,│   │ (Cache,  │  │
│  └──────┬──────┘   │   Teams, DB) │   │  Queue)  │  │
│         │          └──────────────┘   └──────────┘  │
│         │                                            │
│         ▼                                            │
│  ┌─────────────────────────────────────┐             │
│  │         OpenSearch (SIEM)           │             │
│  │  participant events, solve logs,    │             │
│  │  flag submissions, scoreboard API   │             │
│  └─────────────────────────────────────┘             │
└──────────────────────────────────────────────────────┘
```

---

## Quick Start

```bash
git clone https://github.com/SaadNamoune/CyberSiege-Platform.git
cd CyberSiege-Platform
cp .env.example .env
docker compose up -d
# Platform available at http://localhost:8000
```

---

## Challenge Categories

| Category | Count | Difficulty | DZ-Specific |
|---|---|---|---|
| Web Exploitation | 25 | Easy–Hard | DZ e-gov portals |
| Cryptography | 20 | Medium–Hard | — |
| Reverse Engineering | 15 | Hard | — |
| Forensics | 18 | Easy–Hard | Algerian file formats |
| Network Security | 12 | Medium | AT network topology |
| OSINT Algeria | 10 | Easy–Medium | ✅ DZ-specific |
| SIEM & Log Analysis | 8 | Medium–Hard | ✅ DZ-specific |

---

## Research Context

Used as the competition platform for the **ESI Alger Cyber Cup** and national cybersecurity awareness campaigns organized in partnership with ANSSI-DZ (Agence Nationale de la Sécurité des Systèmes d'Information d'Algérie).

---

## Author

**Saad Namoune** — ESI Alger | Cybersecurity Specialist at ENGISOFT.NET  
[GitHub](https://github.com/SaadNamoune) · [Email](mailto:saad.namoune28@gmail.com)
