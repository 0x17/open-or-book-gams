"""Multi-Commodity Network Flow (open-optimization-or-book, ch. 2).

Route two commodities from node 1 to node 4 at minimum cost. Each
commodity has its own cost per arc, and the commodities share the arc
capacities. dem(n,k) is negative for supply and positive for demand.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multicommodity_flow_gurobi.ipynb, multicommodity_flow_pulp.ipynb
"""

import gamspy as gp

CAP = {("1", "2"): 20, ("1", "3"): 15, ("2", "4"): 25, ("3", "4"): 20}
# arc: (cost for k1, cost for k2)
COST = {("1", "2"): (2, 3), ("1", "3"): (3, 2), ("2", "4"): (1, 2), ("3", "4"): (2, 1)}


def main() -> gp.Model:
    m = gp.Container()

    n = gp.Set(m, "n", description="node", records=["1", "2", "3", "4"])
    k = gp.Set(m, "k", description="commodity", records=["k1", "k2"])
    i = gp.Alias(m, "i", n)
    j = gp.Alias(m, "j", n)
    arc = gp.Set(m, "arc", domain=[i, j], description="arc", records=list(CAP))

    cap = gp.Parameter(m, "cap", domain=[i, j], description="arc capacity",
                       records=[(a, b, c) for (a, b), c in CAP.items()])
    cost = gp.Parameter(m, "cost", domain=[i, j, k], description="cost per unit of commodity k on the arc",
                        records=[(a, b, kk, c) for (a, b), cs in COST.items()
                                 for kk, c in zip(["k1", "k2"], cs)])
    dem = gp.Parameter(m, "dem", domain=[n, k], description="demand (negative: supply)",
                       records=[("1", "k1", -10), ("1", "k2", -5), ("4", "k1", 10), ("4", "k2", 5)])

    f = gp.Variable(m, "f", type="positive", domain=[i, j, k], description="flow of commodity k on the arc")

    capacity = gp.Equation(m, "capacity", domain=[i, j], description="shared arc capacity")
    capacity[arc[i, j]] = gp.Sum(k, f[i, j, k]) <= cap[i, j]
    balance = gp.Equation(m, "balance", domain=[n, k],
                          description="flow conservation per node and commodity")
    balance[n, k] = gp.Sum(arc[n, j], f[n, j, k]) - gp.Sum(arc[i, n], f[i, n, k]) == -dem[n, k]

    mcf = gp.Model(m, "mcf", equations=[capacity, balance], problem="LP", sense="MIN",
                   objective=gp.Sum((arc[i, j], k), cost[i, j, k] * f[i, j, k]))
    mcf.solve()
    return mcf


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    f = model.container["f"].records
    print(f[f["level"] > 0][["i", "j", "k", "level"]])
