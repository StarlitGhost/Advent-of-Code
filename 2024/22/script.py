from GhostyUtils import aoc


def prune(number: int) -> int:
    return number % 16777216


def evolve(number: int, repeat: int = 1) -> int:
    for r in range(repeat):
        number ^= number * 64
        number = prune(number)

        number ^= number // 32
        number = prune(number)

        number ^= number * 2048
        number = prune(number)

    return number


def main():
    inputs = list(map(int, aoc.read_lines()))
    print(f"p1: {sum(evolve(i, 2000) for i in inputs)}")


if __name__ == "__main__":
    main()
