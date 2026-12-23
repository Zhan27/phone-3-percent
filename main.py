"""Your phone at 3%: writes its dying one-liner to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Tell my charger I loved her, tell the group chat nothing, and for "
    "the love of god don't open the camera — that's how I die."
)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
