"""Empty Mug, 3 PM: The Refill Text — one text, written exactly as judged."""

import hashlib
import sys
from pathlib import Path

TEXT = (
    "3:00 PM: I'm empty, and I felt that last sip leave through my handle. "
    "Refill me before I start clinking at passersby like a beggar's cup."
)

EXPECTED_BYTES = 137
EXPECTED_SHA256 = "0051c80af1ed6b936700773299a22e648de33eb678a281e924cf9d71161f35a4"


def main() -> None:
    payload = TEXT.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


if __name__ == "__main__":
    main()
