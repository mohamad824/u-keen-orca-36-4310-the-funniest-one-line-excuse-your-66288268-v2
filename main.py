import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
ENTRY_TEXT = "I'm not slow, I'm buffering Monday one bean at a time and calling it a software update."
MAX_CHARS = 160


def main() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"entry text exceeds {MAX_CHARS} characters: {len(ENTRY_TEXT)}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
