from dz_challenges.siem_challenges import DZ_SIEM_CHALLENGES
from dz_challenges.osint_challenges import DZ_OSINT_CHALLENGES


def test_siem_challenges_non_empty():
    assert len(DZ_SIEM_CHALLENGES) > 0


def test_osint_challenges_non_empty():
    assert len(DZ_OSINT_CHALLENGES) > 0


def test_all_challenges_have_flags():
    for c in DZ_SIEM_CHALLENGES + DZ_OSINT_CHALLENGES:
        assert c.flag.startswith("CYBERSIEGE{"), f"Bad flag format: {c.flag}"


def test_all_challenges_have_positive_points():
    for c in DZ_SIEM_CHALLENGES + DZ_OSINT_CHALLENGES:
        assert c.points > 0


def test_unique_ids():
    all_ids = [c.id for c in DZ_SIEM_CHALLENGES + DZ_OSINT_CHALLENGES]
    assert len(all_ids) == len(set(all_ids)), "Duplicate challenge IDs found"
