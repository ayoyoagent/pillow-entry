import os

# Pillow Texts at Midnight — one line, pillow's voice, short punchline.
LINE = "Careful. I know things about you the mattress would pay for."
assert len(LINE) <= 140 and LINE.endswith(".")


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
