from GhostyUtils import aoc
from GhostyUtils.grid import Grid
from GhostyUtils.vec2 import Dir, Vec2


def aligned_squares(grid):
    squares = 0
    for tl in grid.find_all('#'):
        for length in range(1, grid.width() - tl[0]):
            right = Vec2(Dir.RIGHT) * length
            down = Vec2(Dir.DOWN) * length
            tr = tl + right
            bl = tl + down
            br = bl + right
            if not all(grid.in_bounds(pos) for pos in [bl, br, tr]):
                continue
            squares += all(grid[pos] == '#' for pos in [tr, bl, br])
    return squares


def unaligned_squares(grid):
    squares = 0
    for tl in grid.find_all('#'):
        for tr in grid.find_all_in_region('#', tuple(tl + Vec2(Dir.SE)),
                                          (grid.width(), grid.height())):
            tl_tr = Vec2(tr) - Vec2(tl)
            tl_bl = (tl_tr[1], -tl_tr[0])
            bl = Vec2(tl) + tl_bl
            br = Vec2(bl) + tl_tr
            if not all(grid.in_bounds(pos) for pos in [bl, br, tr]):
                continue
            squares += all(grid[pos] == '#' for pos in [tr, bl, br])
    return squares


def main():
    grid = Grid(aoc.read_lines())

    p1 = aligned_squares(grid)
    p2 = p1 + unaligned_squares(grid)

    print("p1:", p1)
    print("p2:", p2)

    return p1, p2


if __name__ == "__main__":
    main()
