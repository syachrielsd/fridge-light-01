import os

LINE = (
    "3:07 a.m. you ate half of Maya's birthday cake with a soup spoon, "
    "mumbling 'just leveling it,' blamed Miso the cat at breakfast; "
    "I've lit that alibi 11 nights."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
