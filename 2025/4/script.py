from GhostyUtils import aoc
from GhostyUtils.grid import Grid
from GhostyUtils.vec2 import Vec2

from collections import Counter


def certify(grid: Grid):
    forklift_certified = []
    for pos in grid.find_all('@'):
        count = Counter(grid[nb] for nb in grid.neighbours(pos))
        if count['@'] < 4:
            forklift_certified.append(pos)

    return forklift_certified


def forklift(grid: Grid, forklift_certified: list[Vec2]):
    for certified in forklift_certified:
        grid[certified] = '.'


def render(grid, forklift_certified):
    rolls = len(forklift_certified)
    if rolls > 0:
        print("")
        print(f"Remove {rolls} roll{'s' if rolls > 1 else ''} of paper:")
    print(grid.render_with_overlays([{pos: 'x' for pos in forklift_certified}]))


def main():
    grid = Grid(aoc.read_lines())

    forklift_certified = certify(grid)

    if aoc.args.verbose:
        print("Initial state:")
        render(grid, [])
        render(grid, forklift_certified)

    p1 = len(forklift_certified)
    p2 = p1

    forklift(grid, forklift_certified)

    while forklift_certified := certify(grid):
        if aoc.args.verbose:
            render(grid, forklift_certified)
        p2 += len(forklift_certified)
        forklift(grid, forklift_certified)

    if aoc.args.verbose:
        print("")
    print("p1:", p1)
    print("p2:", p2)

    return p1, p2


if __name__ == "__main__":
    main()
