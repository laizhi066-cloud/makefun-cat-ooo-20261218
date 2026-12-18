"""Cat out-of-office entry: one line to /output/entry.txt."""
from pathlib import Path

ENTRY = "I am unavailable until the food bowl is refilled to the rim; your emergency has been noted and slept on for 6 hours."

# 116 chars; the bounty allows at most 200 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
