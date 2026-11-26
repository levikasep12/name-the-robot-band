"""Name the Robot Band — make.fun entry.

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt (200 characters or fewer, deterministic).
"""

import os

ENTRY = (
    "The Roomba Stones \u2014 hit single \u2018Dust in the Wind\u2019: "
    "three minutes of bumping into the same chair, then dying under the sofa."
)


def _write(text: str) -> str:
    """Write text to /output/entry.txt, falling back beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = ["/output", os.path.join(here, "output")]
    last_error = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return path
        except OSError as exc:  # e.g. /output not writable in some sandbox
            last_error = exc
    raise last_error


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    _write(text)


if __name__ == "__main__":
    main()
