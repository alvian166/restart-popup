import os

LINE = (
    "Restart required. Yes, now. Yes, mid-sentence. "
    "Your 40 tabs and unsaved draft had a good run. "
    "[Restart now] [Snooze (we'll return during your presentation)]"
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
