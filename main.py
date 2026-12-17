import os

TEXT = (
    "Screenshot taken. This argument is now evidence at "
    "Thanksgiving, Grandma presiding. Anyone typing another "
    "paragraph becomes her unpaid tech support."
)


def check_gate(text):
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > 25:
        raise ValueError("one reply, at most 25 words")
    return text


def main():
    text = check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
