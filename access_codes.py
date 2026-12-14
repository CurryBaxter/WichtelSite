import base64
import hashlib
import hmac

from draw import NAMES, YEAR


def participant_code(seed: str, name: str) -> str:
    message = f"wichtel-zugang/v1/{YEAR}/{name}".encode()
    digest = hmac.digest(seed.encode(), message, hashlib.sha256)
    letters = base64.b32encode(digest[:10]).decode("ascii")
    return "-".join(letters[i:i + 4] for i in range(0, len(letters), 4))


def identify(seed: str, entered: str) -> str | None:
    compact = entered.strip().replace("-", "")
    if not compact.isascii() or len(compact) != 16:
        return None
    for name in NAMES:
        expected = participant_code(seed, name).replace("-", "")
        if hmac.compare_digest(compact.upper(), expected):
            return name
    return None


if __name__ == "__main__":
    import tomllib
    from pathlib import Path

    path = Path(__file__).parent / ".streamlit/secrets.toml"
    with path.open("rb") as file:
        seed = tomllib.load(file)["WICHTEL_SEED"]
    for name in NAMES:
        print(f"{name}: {participant_code(seed, name)}")
