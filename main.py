import sys
from pathlib import Path


EXCUSE = "I promised myself I'd get dressed as soon as I finished my coffee, so I've been microwaving the last inch since nine."


def main():
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"Expected 1 to 200 characters, got {len(EXCUSE)}")
    if EXCUSE.splitlines() != [EXCUSE]:
        raise ValueError("The excuse must contain no line breaks")
    if not EXCUSE.strip():
        raise ValueError("The excuse cannot be blank")

    output = Path(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((EXCUSE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
