import os
import sys

LINE = "Sorry I'm late—a film crew closed my street to shoot a scene about a man running late."


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(LINE) <= 180, "entry line must be 1-180 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-empty line"
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
