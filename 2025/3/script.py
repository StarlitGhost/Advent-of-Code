from GhostyUtils import aoc


def joltage(bank, num_on):
    joltage = []
    prev_bat = -1
    bank_len = len(bank)
    for r in range(num_on-1, -1, -1):
        joltage.append(max(bank[prev_bat + 1:bank_len - r]))
        prev_bat += bank[prev_bat + 1:].index(joltage[-1]) + 1
    return int("".join(str(b) for b in joltage))


def main():
    p1 = 0
    p2 = 0
    for bank in aoc.read_lines():
        bank = [int(b) for b in bank]
        p1 += joltage(bank, 2)
        p2 += joltage(bank, 12)

    print("p1:", p1)
    print("p2:", p2)

    return p1, p2


if __name__ == "__main__":
    main()
