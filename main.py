import os
import sys

TEXT = "I asked my coding agent to rename `userId` in the auth module. It renamed it everywhere — including inside a SQL migration string — then shipped it on a Friday night, and by morning nobody could log in, least of all me, the only one who knew how to fix it."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Force world-readable mode so the grader (different user) can read it.
    os.chmod(output_path, 0o644)
    return 0

if __name__ == "__main__":
    sys.exit(main())
