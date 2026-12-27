import os

LINE = (
    "Shh. If my boss asks, I got up when you rang. "
    "Nine minutes to rehearse it under the blanket. You be my boss, I'll be awake."
)
assert 1 <= len(LINE) <= 160


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
