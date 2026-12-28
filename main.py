# Exact minimum set cover by iterative-deepening decision search.
#
# Instead of searching for the best cover directly, this asks the
# yes/no question "can k subsets cover everything?" for k starting at
# a packing lower bound and rising until the answer is yes; the first
# feasible k is the optimum, and a greedy cover caps the search from
# above. The decision search branches on the uncovered element with
# the fewest covering subsets, prunes when a packing of incompatible
# uncovered elements already needs more subsets than remain, and
# memoises (uncovered mask, subsets left) pairs proven infeasible.
# Subsets are Python-int bitmasks; dominated subsets are dropped up
# front. Reads /input/<id>.in, writes /output/<id>.out
# (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override for grade-local).

import os


def minimum_cover(width, subsets):
    full = (1 << width) - 1
    union = 0
    for s in subsets:
        union |= s
    if union != full:
        return -1
    if not full:
        return 0

    subsets = sorted({s for s in subsets if s},
                     key=int.bit_count, reverse=True)
    useful = []
    for s in subsets:
        if not any(s | t == t for t in useful):
            useful.append(s)
    subsets = useful
    largest = subsets[0].bit_count()

    by_element = [[] for _ in range(width)]
    for s in subsets:
        rest = s
        while rest:
            bit = rest & -rest
            by_element[bit.bit_length() - 1].append(s)
            rest ^= bit

    conflict = []
    for e in range(width):
        c = 0
        for s in by_element[e]:
            c |= s
        conflict.append(c)

    def packing(mask):
        n = 0
        rest = mask
        while rest:
            bit = rest & -rest
            n += 1
            rest &= ~conflict[bit.bit_length() - 1]
        return n

    # Greedy cover: the upper bound.
    rest = full
    upper = 0
    while rest:
        pick = max(subsets, key=lambda s: (s & rest).bit_count())
        rest &= ~pick
        upper += 1

    # Dual-feasible element weights: w[e] >= 0 and every subset's
    # weights sum to at most 1, so any cover of a mask needs at
    # least the total weight of the mask's elements, rounded up.
    # Built greedily (rarest elements first); the same weights stay
    # valid for every sub-mask the search reaches.
    weight = [0.0] * width
    load = [0.0] * len(subsets)
    order = sorted(range(width), key=lambda e: len(by_element[e]))
    subset_index = {s: i for i, s in enumerate(subsets)}
    for e in order:
        room = 1.0
        for s in by_element[e]:
            room = min(room, 1.0 - load[subset_index[s]])
        if room > 0:
            weight[e] = room
            for s in by_element[e]:
                load[subset_index[s]] += room

    def weight_bound(mask):
        total = 0.0
        rest = mask
        while rest:
            bit = rest & -rest
            total += weight[bit.bit_length() - 1]
            rest ^= bit
        return total

    lower = max(packing(full), -(-width // largest),
                int(weight_bound(full) - 1e-9) + (weight_bound(full) % 1 > 1e-9))
    failed = set()

    def can_cover(mask, left):
        if not mask:
            return True
        if left == 0:
            return False
        if -(-mask.bit_count() // largest) > left:
            return False
        if packing(mask) > left:
            return False
        key = (mask, left)
        if key in failed:
            return False
        branch = None
        rest = mask
        while rest:
            bit = rest & -rest
            options = by_element[bit.bit_length() - 1]
            if branch is None or len(options) < len(branch):
                branch = options
                if len(options) <= 2:
                    break
            rest ^= bit
        # branch is already largest-first; skip a subset whose new
        # elements are contained in an earlier option's.
        tried = []
        for s in branch:
            gain = s & mask
            if any(gain | t == t for t in tried):
                continue
            tried.append(gain)
            if can_cover(mask & ~s, left - 1):
                return True
        failed.add(key)
        return False

    for k in range(lower, upper):
        if can_cover(full, k):
            return k
    return upper


def run():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            numbers = list(map(int, fh.read().split()))
        lines = []
        if numbers:
            cursor = 1
            for _ in range(numbers[0]):
                width, count = numbers[cursor], numbers[cursor + 1]
                cursor += 2
                subsets = []
                for _ in range(count):
                    k = numbers[cursor]
                    cursor += 1
                    mask = 0
                    for e in numbers[cursor:cursor + k]:
                        mask |= 1 << e
                    cursor += k
                    subsets.append(mask)
                lines.append(str(minimum_cover(width, subsets)))
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write("\n".join(lines))
            if lines:
                fh.write("\n")


if __name__ == "__main__":
    run()
