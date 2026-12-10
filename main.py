import os

LINE = "Deploying to production on a Friday at 5 p.m. What could possibly go wrong now?"


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("the last words must fit within 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
