"""Traveling Salesman with Subtour Cuts (open-optimization-or-book).

Find the shortest round trip through n random cities. The model only
requires every city to have two tour edges; solutions can then consist of
several separate cycles (subtours). After each solve, every subtour S gets
the cut "at most |S|-1 edges inside S", and the model is solved again,
until the solution is a single tour. This replaces the Gurobi lazy
constraint callback of the notebook with a solve loop.

Cities: first n cities of the notebook's instance, from cities_<n>.csv
(written by tools/tsp_cities.py). Call main(415) for the book's instance.

Source: https://github.com/open-optimization/open-optimization-or-book
        instructive-code/TSP-Compare Algorithms.ipynb
"""

import csv
from pathlib import Path

import gamspy as gp


def cycles(edges: list[tuple[str, str]]) -> list[set[str]]:
    """Split the chosen edges into cycles (every city has two edges)."""
    neighbours: dict[str, list[str]] = {}
    for a, b in edges:
        neighbours.setdefault(a, []).append(b)
        neighbours.setdefault(b, []).append(a)
    found, seen = [], set()
    for start in neighbours:
        if start in seen:
            continue
        comp, front = {start}, [start]
        while front:
            front = [b for a in front for b in neighbours[a] if b not in comp]
            comp.update(front)
        seen |= comp
        found.append(comp)
    return found


def main(n: int = 15) -> gp.Model:
    with open(Path(__file__).parent / f"cities_{n}.csv", newline="") as f:
        rows = list(csv.DictReader(f))

    m = gp.Container()

    i = gp.Set(m, "i", description="city", records=[r["city"] for r in rows])
    xy = gp.Set(m, "xy", description="coordinate", records=["x", "y"])
    j = gp.Alias(m, "j", i)
    pos = gp.Parameter(m, "pos", domain=[i, xy], description="city coordinates",
                       records=[(r["city"], k, int(r[k])) for r in rows for k in ("x", "y")])

    # Each undirected edge is stored once, as (i,j) with j before i.
    e = gp.Set(m, "e", domain=[i, j], description="edge")
    e[i, j] = gp.Ord(j) < gp.Ord(i)
    c = gp.Parameter(m, "c", domain=[i, j], description="edge length")
    c[e[i, j]] = gp.math.sqrt(gp.Sum(xy, gp.math.sqr(pos[i, xy] - pos[j, xy])))

    cc = gp.Set(m, "cc", description="possible cuts", records=[f"cut{k}" for k in range(1, 5001)])
    cut = gp.Set(m, "cut", domain=cc, description="cuts added so far")
    in_s = gp.Set(m, "inS", domain=[cc, i], description="cities in the subtour of cut cc")

    x = gp.Variable(m, "x", type="binary", domain=[i, j], description="edge is in the tour")

    degree = gp.Equation(m, "degree", domain=i, description="two tour edges at every city")
    degree[i] = gp.Sum(e[i, j], x[i, j]) + gp.Sum(e[j, i], x[j, i]) == 2
    subtour = gp.Equation(m, "subtour", domain=cc, description="at most |S|-1 edges inside subtour S")
    subtour[cut] = (gp.Sum(e[i, j].where[in_s[cut, i] & in_s[cut, j]], x[i, j])
                    <= gp.Sum(i.where[in_s[cut, i]], 1) - 1)

    tsp = gp.Model(m, "tsp", equations=[degree, subtour], problem="MIP", sense="MIN",
                   objective=gp.Sum(e[i, j], c[i, j] * x[i, j]))

    cuts: list[set[str]] = []
    while True:
        tsp.solve()
        assert tsp.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer), tsp.status
        sol = x.records
        chosen = sol[sol["level"] > 0.5]
        subtours = [s for s in cycles(list(zip(chosen["i"], chosen["j"]))) if len(s) < n]
        if not subtours:
            return tsp
        cuts += subtours
        assert len(cuts) <= len(cc.records), "too many cuts, enlarge set cc"
        # The cut sets are data of the model; changing them and solving again
        # regenerates the subtour equations with the new cuts.
        cut.setRecords([f"cut{k}" for k in range(1, len(cuts) + 1)])
        in_s.setRecords([(f"cut{k}", city) for k, s in enumerate(cuts, 1) for city in sorted(s)])


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " tour length:", model.objective_value)
