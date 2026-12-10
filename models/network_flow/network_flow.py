"""Minimum-Cost Network Flow (open-optimization-or-book, ch. 2).

Ship goods from two warehouses to two stores at minimum cost. Each route
has a cost per unit and a capacity; warehouses cannot ship more than their
supply and each store receives exactly its demand.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        network_flow_gurobi.ipynb, network_flow_pulp.ipynb
"""

import gamspy as gp

# route: (cost per unit, capacity)
ROUTES = {("W1", "S1"): (4, 15), ("W1", "S2"): (6, 10), ("W2", "S1"): (5, 20), ("W2", "S2"): (2, 20)}


def main() -> gp.Model:
    m = gp.Container()

    w = gp.Set(m, "w", description="warehouse", records=["W1", "W2"])
    s = gp.Set(m, "s", description="store", records=["S1", "S2"])

    supply = gp.Parameter(m, "supply", domain=w, description="units available",
                          records=[("W1", 20), ("W2", 30)])
    demand = gp.Parameter(m, "demand", domain=s, description="units required",
                          records=[("S1", 25), ("S2", 25)])
    cost = gp.Parameter(m, "cost", domain=[w, s], description="cost per unit shipped",
                        records=[(a, b, c) for (a, b), (c, _) in ROUTES.items()])
    cap = gp.Parameter(m, "cap", domain=[w, s], description="route capacity",
                       records=[(a, b, u) for (a, b), (_, u) in ROUTES.items()])

    x = gp.Variable(m, "x", type="positive", domain=[w, s], description="units shipped")
    x.up[w, s] = cap[w, s]

    ship = gp.Equation(m, "ship", domain=w, description="supply limit")
    ship[w] = gp.Sum(s, x[w, s]) <= supply[w]
    receive = gp.Equation(m, "receive", domain=s, description="demand")
    receive[s] = gp.Sum(w, x[w, s]) == demand[s]

    mincost = gp.Model(m, "mincost", equations=[ship, receive], problem="LP", sense="MIN",
                       objective=gp.Sum((w, s), cost[w, s] * x[w, s]))
    mincost.solve()
    return mincost


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    print(model.container["x"].records[["w", "s", "level"]])
