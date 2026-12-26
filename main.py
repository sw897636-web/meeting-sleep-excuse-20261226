import os

ENTRY = "Sorry — I wasn't asleep. I dreamed the pie chart ate the bar chart. That's engagement, right?"


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 1-160 character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
