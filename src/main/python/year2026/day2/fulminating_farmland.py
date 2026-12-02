from pathlib import Path

from year2026.day2.part_one import part_one
from year2026.day2.part_two import part_two

FILE = Path(__file__).parent / "puzzle.input"


def main() -> None:
    string = FILE.read_text().strip()
    print(f"Part One: {part_one(string)}")
    print(f"Part Two: {part_two(string)}")


if __name__ == "__main__":
    main()
