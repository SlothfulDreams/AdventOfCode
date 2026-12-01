from heapq import heapify, heappop, heappush
from math import prod
from collections import defaultdict

def read_input(path: str) -> list[str]:
    with open(path, "r") as file:
        return file.read().splitlines()

def part_one(lines: list[str]) -> int:
    hash_map = defaultdict(int)
    for num in lines:
        hash_map[num] += 1

    h = []

    for key, freq in hash_map.items():
        heappush(h, (-freq, key))

    res = 1
    for _ in range(3):
        freq, key = heappop(h)
        res *= int(key)

    return res

def part_two(lines: list[str]) -> int:
    hash_map = defaultdict(int)
    for num in lines:
        hash_map[num] += 1

    h = []

    for key, freq in hash_map.items():
        heappush(h, (freq, key))

    res = 1
    for _ in range(3):
        freq, key = heappop(h)
        res *= int(key)

    return res



if __name__ == "__main__":
    lines = read_input("input.txt")
    print(part_one(lines))
    print(part_two(lines))
