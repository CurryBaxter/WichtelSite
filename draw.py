from hashlib import sha256
from itertools import permutations

YEAR = 2026
NAMES = ("Susi", "Paul", "Lars", "Christin", "Mama", "Papa", "Antonia", "Felix")
EXCLUSIONS = {"Susi": {"Lars", "Christin"}, "Antonia": {"Lars", "Christin"}}


def draw(seed: str) -> dict[str, str]:
    # Bei acht Personen gibt es nur 8! mögliche Zuordnungen.
    allowed = [
        set(NAMES) - {name} - EXCLUSIONS.get(name, set())
        for name in NAMES
    ]
    choices = [
        recipients
        for recipients in permutations(NAMES)
        if all(recipient in options for recipient, options in zip(recipients, allowed))
    ]
    if not choices:
        raise ValueError("Mit diesen Ausschlüssen ist keine vollständige Auslosung möglich.")

    digest = sha256(f"{YEAR}/{seed}".encode()).digest()
    index = int.from_bytes(digest, "big") % len(choices)
    return dict(zip(NAMES, choices[index]))
