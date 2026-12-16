import sys
from pathlib import Path


def part1(lines):
  return None


def part2(lines):
  return None


name = sys.argv[1] if len(sys.argv) > 1 else "1.txt"
lines = (Path(__file__).parent / name).read_text().splitlines()

print(part1(lines))
print(part2(lines))
