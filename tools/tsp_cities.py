"""Write the random TSP cities of the book's notebook and, optionally, solve them exactly.

Usage: python tools/tsp_cities.py <n> [--held-karp]

Generates the first n of the cities in instructive-code/TSP-Compare Algorithms.ipynb
(random.seed(1), integer coordinates 0..100) and writes them to
models/tsp/cities_<n>.csv. City k of the notebook (0-based) is named c<k+1>.
With --held-karp it also prints the optimal tour length, computed with the
Held-Karp dynamic program (exact, O(2^n n^2); fine up to about 15 cities).
"""

import argparse
import itertools
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "models" / "tsp"


def cities(n: int) -> list[tuple[int, int]]:
    random.seed(1)
    return [(random.randint(0, 100), random.randint(0, 100)) for _ in range(n)]


def held_karp(points: list[tuple[int, int]]) -> float:
    n = len(points)
    dist = [[math.dist(p, q) for q in points] for p in points]
    # best[(S, k)]: shortest path from city 0 through all cities in S, ending in k (k in S, 0 not in S)
    best = {(1 << k, k): dist[0][k] for k in range(1, n)}
    for size in range(2, n):
        for subset in itertools.combinations(range(1, n), size):
            mask = sum(1 << k for k in subset)
            for k in subset:
                prev = mask & ~(1 << k)
                best[(mask, k)] = min(best[(prev, m)] + dist[m][k] for m in subset if m != k)
    full = (1 << n) - 2
    return min(best[(full, k)] + dist[k][0] for k in range(1, n))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("n", type=int, help="number of cities")
    parser.add_argument("--held-karp", action="store_true", help="print the optimal tour length")
    args = parser.parse_args()

    points = cities(args.n)
    path = OUT / f"cities_{args.n}.csv"
    path.write_text("city,x,y\n" + "".join(f"c{k + 1},{x},{y}\n" for k, (x, y) in enumerate(points)))
    print(f"wrote {path}")
    if args.held_karp:
        print(f"optimal tour length: {held_karp(points)!r}")
