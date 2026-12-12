import os

LINE = (
    "Sorry, I dropped you at 2:14 AM \u2014 your neighbor's microwave was "
    "screaming on my channel, 19 devices were fighting, and I chose the "
    "fridge. It never asks for 4K."
)


def validate(line):
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")
    return line


def main():
    line = validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
