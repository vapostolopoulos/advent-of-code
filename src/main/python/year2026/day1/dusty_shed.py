from pathlib import Path

from year2026.day1.part_one import part_one
from year2026.day1.part_two import part_two

FILE = Path(__file__).parent / "puzzle.input"


def main() -> None:
    strings = FILE.read_text().strip().split("\n")
    print(f"Part One: {part_one(strings)}")
    print(f"Part Two: {part_two(strings)}")


if __name__ == "__main__":
    main()
