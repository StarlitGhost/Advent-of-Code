from GhostyUtils import aoc
from collections import Counter
import operator as op
from functools import reduce


def main():
    counter = Counter(int(num) for num in aoc.read_lines())
    most_common_order = counter.most_common()
    print("p1:", reduce(op.mul, (num for num, count in most_common_order[:3])))
    print("p2:", reduce(op.mul, (num for num, count in most_common_order[-3:])))


if __name__ == "__main__":
    main()
