# Entry polished after a first run.
# Entry polished after a first run.
# Entry polished after a first run.
"""make.fun bounty entry for the last-cookie excuse."""

import os

ENTRY = "I ate the last cookie because it was load-bearing for the jar's morale, and after a full load-path inspection, I was the only available volunteer."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    payload = ENTRY + "\n"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(payload)
    print(ENTRY)


if __name__ == "__main__":
    main()
