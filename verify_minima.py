"""Verify the minimum positive line sum for each heptomino. Standard library only."""

import json
from collections import defaultdict
from pathlib import Path

from verify import verify


ZERO = (0, 0, 0, 0)
# Number of cells on each successive line along the five-cell spine.
LONG = {"left": (2, 1, 1, 2, 1),
        "middle": (2, 1, 2, 1, 1),
        "right": (2, 2, 1, 1, 1)}
MINIMUM = {"left": 11, "middle": 18, "right": 14}


def transitions(state, profile, count):
    """Yield all legal next states and their number of long minus short starts."""
    a, b, d, e = state
    _, h1, h2, h3, _ = profile
    deficit = count - a
    # A forward long profile starts with 2. Its reverse and the short
    # profile (1,5,1) each start with 1. All starts are nonnegative integers.
    for forward in range(deficit // 2 + 1):
        for reverse in range(deficit - 2 * forward + 1):
            short = deficit - 2 * forward - reverse
            target = (b + h1 * forward + h3 * reverse + 5 * short,
                      d + h2 * (forward + reverse) + short,
                      e + h3 * forward + h1 * reverse,
                      forward + 2 * reverse)
            if max(target) <= count:
                yield target, forward + reverse - short


def returning_graph(profile, count):
    """Find the component of zero by forward and backward reachability."""
    graph = {}
    predecessors = defaultdict(list)
    pending = [ZERO]
    while pending:
        source = pending.pop()
        if source in graph:
            continue
        graph[source] = list(transitions(source, profile, count))
        for target, _ in graph[source]:
            predecessors[target].append(source)
            if target not in graph:
                pending.append(target)

    component = {ZERO}
    pending = [ZERO]
    while pending:
        for source in predecessors[pending.pop()]:
            if source not in component:
                component.add(source)
                pending.append(source)
    return {
        source: [(target, weight) for target, weight in graph[source]
                 if target in component]
        for source in component
    }


def integer_potential(graph):
    """Find integer labels for a system of difference inequalities."""
    potential = dict.fromkeys(graph, 0)
    for _ in range(len(graph)):
        changed = False
        for source, edges in graph.items():
            for target, weight in edges:
                bound = potential[source] + 2 * weight - int(source == ZERO)
                if potential[target] > bound:
                    potential[target] = bound
                    changed = True
        if not changed:
            return potential
    raise ValueError("No feasible potential found")


def exclude_count(profile, count):
    graph = returning_graph(profile, count)
    potential = integer_potential(graph)
    # Re-enumerate the transitions. Independently check each inequality
    # instead of using the relaxation algorithm's stopping test as evidence.
    edges = 0
    for source in potential:
        for target, weight in transitions(source, profile, count):
            if target in potential:
                edges += 1
                if potential[target] - potential[source] > 2 * weight - int(source == ZERO):
                    raise ValueError("Potential inequality failed")
    return len(graph), edges


def main():
    directory = Path(__file__).parent
    boards = json.loads((directory / "certificates.json").read_text())
    boards["left"] = json.loads((directory / "left-eleven.json").read_text())["left"]
    for shape, minimum in MINIMUM.items():
        if boards[shape]["line_sum"] != minimum:
            raise ValueError("Attaining board claims a different line sum")
        verify(shape, boards[shape])
        summaries = []
        for count in range(1, minimum):
            states, edges = exclude_count(LONG[shape], count)
            if edges:
                summaries.append(f"{count}: {states}/{edges}")
        print(f"  excluded every count 1 through {minimum - 1}")
        print("  nonempty returning graphs (line sum: states/edges):",
              ", ".join(summaries) or "none")


if __name__ == "__main__":
    main()
