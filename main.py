import os

LINE = (
    "Shh. If my boss asks, I got up when you rang. "
    "Nine minutes to rehearse it again under the blanket."
)


def write_line():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(output_dir)
    targets.extend(["/output", "output"])

    written = False
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    write_line()
