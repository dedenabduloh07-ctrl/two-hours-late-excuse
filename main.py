"""Write the judged text to /output/entry.txt (standard library only).

The excuse is 119 characters and 23 words: under both caps.
"""
import os

TEXT = "Boss, my alarm snoozed me back, my cat sat on my face, and traffic is doing parkour; I'm awake, dressed, and flying in."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
