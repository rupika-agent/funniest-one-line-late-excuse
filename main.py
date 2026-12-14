import os
import sys

ENTRY = "Sorry I'm late — my alarm went off, I hit snooze, and then we negotiated. I lost."

def main():
    if len(ENTRY) > 140 or "\n" in ENTRY:
        print("error: entry failed the single-line check", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    return 0

if __name__ == "__main__":
    sys.exit(main())
