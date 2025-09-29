from argparse import ArgumentParser

def estimate_crew(volume_cuft: int, bulky_count: int, stair_flights: int, long_distance: bool) -> int:
    num_crews = 2
    if volume_cuft > 480:
        # add 1 for more than 480 cuft
        num_crews += 1

    # add 1 per two bulky items
    num_crews += bulky_count // 2

    # add 1 if more than 2 flights
    if stair_flights >= 3:
        num_crews += 1

    # add 1 for long distance
    if long_distance:
        num_crews += 1
    return num_crews

def main():
    ap = ArgumentParser()
    ap.add_argument('-v', '--volume', type=int, required=True)
    ap.add_argument('-b', '--bulky', type=int, default=0, required=False)
    ap.add_argument('-s', '--stairs', type=int, required=True)
    ap.add_argument('-l', '--longdistance', action='store_true', required=False, default=False)

    opts = ap.parse_args()

    answer = estimate_crew(opts.volume, opts.bulky, opts.stairs, opts.longdistance)

    print(answer)

if __name__ == '__main__':
    main()