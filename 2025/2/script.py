from GhostyUtils import aoc


def validate_p1(_id: int):
    str_id = str(_id)
    midpoint = len(str_id) // 2
    if aoc.args.verbose:
        print(_id, str_id[:midpoint], str_id[midpoint:])
    if str_id[:midpoint] == str_id[midpoint:]:
        return False
    return True


def validate_p2(_id: int):
    str_id = str(_id)
    chunk_size = len(str_id) // 2

    def chunk(str_id: str, chunk_size: int):
        return (str_id[pos:pos + chunk_size] for pos in range(0, len(str_id), chunk_size))

    while chunk_size > 0:
        if len(str_id) % chunk_size != 0:
            chunk_size -= 1
            continue
        chonks = set(id_part for id_part in chunk(str_id, chunk_size))
        if aoc.args.verbose:
            print(chonks)
        if len(chonks) == 1:
            return False
        chunk_size -= 1
    return True


def main():
    p1_sum = 0
    p2_sum = 0
    for id_range in aoc.read().split(','):
        start, end = map(int, id_range.split('-'))
        for _id in range(start, end + 1):
            if not validate_p1(_id):
                p1_sum += _id
            if not validate_p2(_id):
                p2_sum += _id

    print("p1:", p1_sum)
    print("p2:", p2_sum)

    return p1_sum, p2_sum


if __name__ == "__main__":
    main()
