from GhostyUtils import aoc


def main():
    pos = 50
    maxDial = 99
    p1 = 0
    p2 = 0

    for turn in aoc.read_lines():
        turn, ticks = turn[0], int(turn[1:])
        ticks = ticks if turn == "R" else -ticks
        hundreds, newPos = divmod(pos + ticks, maxDial + 1)

        if ticks > 0:
            p2 += hundreds
            if aoc.args.verbose:
                print(f"{turn}{ticks} {newPos}")
        else:
            p2 -= hundreds
            if pos == 0:
                p2 -= 1
            if newPos == 0:
                p2 += 1
            if aoc.args.verbose:
                print(f"{turn}{-ticks} {newPos}")

        pos = newPos

        if pos == 0:
            p1 += 1

    print("p1:", p1)
    print("p2:", p2)

    return p1, p2


if __name__ == "__main__":
    main()
