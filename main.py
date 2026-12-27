"""Write the one line said to the alarm clock."""

import os

LINE = (
    "Shh. If my boss asks, I got up when you rang. "
    "Nine minutes to rehearse it under the blanket until it sounds true."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.extend(["/output", "output"])
    return dirs


def main():
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
