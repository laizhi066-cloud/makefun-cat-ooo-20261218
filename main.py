# The cat has left an auto-reply. This script files it.
import pathlib

reply = "I am unavailable until the food bowl is refilled to the rim; your emergency has been noted and slept on for 6 hours."
cap = 200

def main() -> None:
    checks = [
        ("single line", "\n" not in reply),
        ("non-empty", len(reply) >= 1),
        ("within cap", len(reply) <= cap),
    ]
    for name, ok in checks:
        if not ok:
            raise ValueError(f"failed check: {name}")

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(reply + "\n", encoding="utf-8")
    print(f"out-of-office filed ({len(reply)}/{cap} chars)")


if __name__ == "__main__":
    main()
