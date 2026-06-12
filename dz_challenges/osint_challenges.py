"""OSINT Algeria challenge definitions."""
from __future__ import annotations
from .siem_challenges import Challenge


DZ_OSINT_CHALLENGES: list[Challenge] = [
    Challenge(
        id=10,
        name="Whois Algeria",
        category="OSINT Algeria",
        description=(
            "Find the administrative contact email registered for the .dz ccTLD authority "
            "and the year the domain nic.dz was first registered.\n\n"
            "Flag format: CYBERSIEGE{email_year}"
        ),
        flag="CYBERSIEGE{hostmaster@nic.dz_1996}",
        points=50,
        difficulty="Easy",
        hints=["Use WHOIS lookup tools for the .dz TLD"],
    ),
    Challenge(
        id=11,
        name="ASN Hunter",
        category="OSINT Algeria",
        description=(
            "Algérie Télécom operates several Autonomous System Numbers. "
            "Find the ASN number and the total IPv4 address space announced by AT's primary AS.\n\n"
            "Flag format: CYBERSIEGE{ASN_ipv4_count}"
        ),
        flag="CYBERSIEGE{AS36947_131072}",
        points=100,
        difficulty="Medium",
        hints=["Use BGP tools like bgp.he.net or RIPE NCC", "Look for Algerie Telecom in the ASN registry"],
    ),
]
