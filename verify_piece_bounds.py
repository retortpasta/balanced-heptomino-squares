"""Rule out smaller tile counts by testing all compatible one-dimensional projections."""

from math import isqrt

from verify_minima import LONG, ZERO, returning_graph


# Entries are (side, line sum, number of copies). The two entries with a
# smaller copy count than the witness pass a necessary projection test.
BOUNDS = {
    "left": (132, [(35, 22, 110)]),
    "middle": (108, [(35, 18, 90)]),
    "right": (68, []),
}


def projection_counts(profile, count, sides):
    """For each side, return all numbers of long-profile starts on a closed walk."""
    graph = returning_graph(profile, count)
    if not graph[ZERO]:
        return {}

    ids = {state: i for i, state in enumerate(graph)}
    edges = [[] for state in graph]
    for source, outgoing in graph.items():
        for target, difference in outgoing:
            # Advancing one line spends count cells. Each newly started
            # profile accounts for seven cells, including its future tails.
            cells = count + sum(target) - sum(source)
            starts, remainder = divmod(cells, 7)
            if remainder or (starts + difference) % 2:
                raise ValueError("invalid transition area or signed count")
            long_starts = (starts + difference) // 2
            if not 0 <= long_starts <= starts:
                raise ValueError("invalid count of long profiles")
            edges[ids[source]].append((ids[target], long_starts))

    origin = ids[ZERO]
    # Bit b represents a path on which exactly b long profiles have started.
    reachable = {origin: 1}
    counts = {}
    for length in range(1, max(sides) + 1):
        following = {}
        for source, bits in reachable.items():
            for target, long_starts in edges[source]:
                following[target] = following.get(target, 0) | (bits << long_starts)
        reachable = following
        if length in sides:
            counts[length] = reachable.get(origin, 0)
    return counts


def smaller_candidates(profile, upper):
    survivors = []
    # For an actual board, count <= side and side * count = 7 * copies.
    for count in range(1, isqrt(7 * upper - 1) + 1):
        sides = {
            n for n in range(count, (7 * upper - 1) // count + 1)
            if (n * count) % 7 == 0
        }
        if not sides:
            continue
        for n, bits in projection_counts(profile, count, sides).items():
            copies = n * count // 7
            # A long row projection contributes a short column projection,
            # hence the two numbers of long profiles must sum to copies.
            compatible = [
                a for a in range(copies // 2 + 1)
                if (bits >> a) & 1 and (bits >> (copies - a)) & 1
            ]
            if compatible:
                survivors.append((n, count, copies))
                pairs = [(a, copies - a) for a in compatible]
                print(f"  {n} x {n}, {count} per line, {copies} copies: {pairs}")
    return sorted(survivors)


def main():
    for shape, (upper, expected) in BOUNDS.items():
        print(f"{shape}: inspecting every candidate with fewer than {upper} copies.")
        if smaller_candidates(LONG[shape], upper) != expected:
            raise ValueError("the computed candidate list differs from the claim")
    print("All finite projection checks passed.")


if __name__ == "__main__":
    main()
