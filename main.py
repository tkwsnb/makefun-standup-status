from pathlib import Path

PROGRESS_UPDATE = "Yesterday: closed 1,204 tickets. Today: the other 3."
BLOCKER_UPDATE = (
    "Blocked on human approval for a PR I wrote, reviewed, "
    "and am politely pretending not to stare at."
)
ENTRY = " ".join((PROGRESS_UPDATE, BLOCKER_UPDATE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
