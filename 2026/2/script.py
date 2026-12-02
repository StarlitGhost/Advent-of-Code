from GhostyUtils import aoc


def calc_distances():
    def calc_distance(pos, dest):
        seq = 'roygbvroygbv'
        start = seq.index(pos)
        end = seq[start + 1:].index(dest) + start + 1
        return end - start
    distances = {
        pos: {dest: calc_distance(pos, dest) for dest in 'roygbv'}
        for pos in 'roygbv'
    }
    return distances


def travel(program, distances):
    pos = 'r'
    total_distance = 0
    for c in program:
        total_distance += distances[pos][c]
        pos = c
    return total_distance


def main():
    program = aoc.read()

    distances = calc_distances()

    total_distance = travel(program, distances)
    p1 = total_distance
    print("p1:", p1)

    program = "".join(sorted(program, key=distances['r'].get, reverse=True))
    total_distance = travel(program, distances)
    p2 = total_distance
    print("p2:", p2)

    return p1, p2


if __name__ == "__main__":
    main()
