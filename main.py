import os

TEXT = "You never empty my crumb tray, so I toasted your bread to the exact shade of six months of crumbs I've been breathing."


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)


if __name__ == "__main__":
    main()
