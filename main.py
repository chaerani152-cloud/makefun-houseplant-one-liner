"""Entry program for make.fun bounty: Your Houseplant's One-Line Review of You
Writes the one-line entry to output/entry.txt
"""
from pathlib import Path
ENTRY = """Five stars for enthusiasm, one star for watering — I am somehow both drowned and thirsty."""
def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(str(out))
if __name__ == "__main__":
    main()
