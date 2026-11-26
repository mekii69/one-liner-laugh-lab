"""One-Liner Laugh Lab entry: writes one funny line to /output/entry.txt."""
import os

LINE = "Incident report: the sock entered my brush housing voluntarily. I merely completed the intake process."

OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
