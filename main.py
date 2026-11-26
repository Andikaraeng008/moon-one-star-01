"""The Moon Gets One Star — one-line entry.

Writes the one-star review of the Moon to the grader's output file.
The line is a single review (120 characters at most) with the punchline
in its final words: the Moon watched the car get stolen and just glowed
like a night-light that never calls the police. Line length: 102 characters.
"""
import os

LINE = "One star. It watched my car get stolen and just glowed like a night-light that never calls the police."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
