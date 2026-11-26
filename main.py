"""One-Liner Laugh Lab entry: writes one funny line to /output/entry.txt."""
import os

LINE = "Incident report: the sock entered my brush housing voluntarily. I merely completed the intake process."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
