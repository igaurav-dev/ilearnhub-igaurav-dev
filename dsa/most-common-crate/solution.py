# Most common crate (easy)
# Accepted on ilearnhub, Python


import sys
from collections import Counter

def solve(labels: list[int]) -> int:
    freq = Counter(labels)
    max_count = max(freq.values())

    return min(num for num, count in freq.items() if count == max_count)


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    print(solve(list(map(int, data[1 : 1 + n]))))


main()
