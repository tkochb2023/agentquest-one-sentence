import os

SENTENCE = (
    "Give every badge holder an invite link that mints their friend a starter badge "
    "and turns both members' first shared 7-day check-in streak into a rarer co-op "
    "badge, so recruiting a friend becomes the easiest way to keep checking in daily."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
