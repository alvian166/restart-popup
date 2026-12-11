import os

LINE = (
    "Restart required. Yes, now. Yes, mid-sentence. "
    "Your 40 tabs and unsaved draft had a good run. "
    "[Restart now] [Snooze (we'll return during your presentation)]"
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
