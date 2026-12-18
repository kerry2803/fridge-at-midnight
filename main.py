"""One Line: The Fridge at Midnight - writes the entry line to /output/entry.txt."""
import os

ENTRY = (
    "At midnight I found my wife's emergency chocolate hidden inside a lettuce bag "
    "in the crisper, and she was already in the doorway asking why I was suddenly eating salad."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the judge gate is 1-280 UTF-8 characters, not only whitespace.
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    if written != ENTRY or not 1 <= len(written) <= 280:
        raise SystemExit("entry.txt failed the read-back gate check")


if __name__ == "__main__":
    main()
