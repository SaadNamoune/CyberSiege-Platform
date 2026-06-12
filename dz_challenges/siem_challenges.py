"""SIEM & Log Analysis challenge definitions for CyberSiege DZ."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Challenge:
    id: int
    name: str
    category: str
    description: str
    flag: str
    points: int
    difficulty: str
    hints: list[str] = field(default_factory=list)
    files: list[str] = field(default_factory=list)


DZ_SIEM_CHALLENGES: list[Challenge] = [
    Challenge(
        id=1,
        name="The SSH Brute",
        category="SIEM & Log Analysis",
        description=(
            "You are given 24 hours of OpenSSH logs from an Algerian government server. "
            "Find the IP address that conducted the most sustained brute-force attack "
            "and extract the attacker's preferred username.\n\n"
            "Flag format: CYBERSIEGE{IP_username}"
        ),
        flag="CYBERSIEGE{218.145.123.45_admin}",
        points=100,
        difficulty="Easy",
        hints=["Use grep or semantic search to find repeated 'Failed password' entries"],
        files=["files/ssh_brute_logs.zip"],
    ),
    Challenge(
        id=2,
        name="APT Persistence",
        category="SIEM & Log Analysis",
        description=(
            "A Windows Event Log export from a Ministry workstation shows signs of APT persistence. "
            "Identify the scheduled task name used for persistence and the C2 domain.\n\n"
            "Flag format: CYBERSIEGE{taskname_c2domain}"
        ),
        flag="CYBERSIEGE{WindowsUpdate_update.dz-cdn.com}",
        points=300,
        difficulty="Hard",
        hints=["Look for Event ID 4698 (scheduled task creation)", "Check DNS query logs for anomalous domains"],
        files=["files/apt_evtx.zip"],
    ),
    Challenge(
        id=3,
        name="Firewall Exfil",
        category="SIEM & Log Analysis",
        description=(
            "Algérie Télécom firewall logs captured over 6 hours. "
            "Detect the data exfiltration event and calculate the total bytes exfiltrated.\n\n"
            "Flag format: CYBERSIEGE{bytes_exfiltrated}"
        ),
        flag="CYBERSIEGE{4829134}",
        points=200,
        difficulty="Medium",
        hints=["Look for large outbound transfers to non-DZ IP ranges after business hours"],
        files=["files/fw_logs.csv"],
    ),
]
