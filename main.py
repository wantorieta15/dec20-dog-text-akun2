"""Emergency cheese dispatch: the driveway cat incident, reported by the dog.

Revision note: 47 barks against one blink — the rent joke sets up the
cheese request as the final clause.
"""

import os

TEXT = (
    "Emergency: the neighbor cat is sitting in OUR driveway like she pays rent. "
    "I barked 47 times. She blinked once. Send backup and the good cheese."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
