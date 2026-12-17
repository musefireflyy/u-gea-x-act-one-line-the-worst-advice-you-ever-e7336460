import os

LINE = "Dad said 'just eyeball the haircut, son' — I did, and my passport photo still looks like a startled coconut."


def main():
    # One confessional line, written exactly as judged.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
