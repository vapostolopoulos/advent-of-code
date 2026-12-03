from pathlib import Path

from year2026.day3.part_one import part_one

FILE = Path(__file__).parent / "puzzle.input"


def main() -> None:
    string = FILE.read_text().strip().split("\n")
    print(f"Part One: {part_one(string)}")


if __name__ == "__main__":
    main()
