from pathlib import Path

# The rent, the hour, and the screenshot are the warning; no extra explanation follows.
MESSAGE = (
    "Don't move February's rent at 3:12 a.m. into that 20x frog coin "
    "because a stranger typed 'send it' — eleven minutes later you'll be "
    "asking your landlord if he accepts -94% screenshots."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
