"""Source-Sink Multi-Commodity Flow (open-optimization-or-book, ch. 2).

The fractional formulation of multi-commodity flow: each commodity k has a
source, a sink and a demand, and f(k,i,j) is the fraction of that demand
routed over arc (i,j). One unit of fraction leaves the source and arrives
at the sink; the arc capacities hold for the actual flow dem(k)*f(k,i,j).

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multicommodity_sourcesink_gurobi.ipynb, multicommodity_sourcesink_pulp.ipynb
"""

import gamspy as gp

# arc: (capacity, cost per unit)
ARCS = {("1", "2"): (10, 1), ("1", "3"): (8, 2), ("2", "3"): (4, 1), ("2", "4"): (7, 3), ("3", "4"): (9, 1)}


def main() -> gp.Model:
    m = gp.Container()

    n = gp.Set(m, "n", description="node", records=["1", "2", "3", "4"])
    k = gp.Set(m, "k", description="commodity", records=["k1", "k2"])
    i = gp.Alias(m, "i", n)
    j = gp.Alias(m, "j", n)
    arc = gp.Set(m, "arc", domain=[i, j], description="arc", records=list(ARCS))
    src = gp.Set(m, "src", domain=[k, n], description="source of commodity", records=[("k1", "1"), ("k2", "1")])
    snk = gp.Set(m, "snk", domain=[k, n], description="sink of commodity", records=[("k1", "4"), ("k2", "4")])

    cap = gp.Parameter(m, "cap", domain=[i, j], description="arc capacity",
                       records=[(a, b, c) for (a, b), (c, _) in ARCS.items()])
    cost = gp.Parameter(m, "cost", domain=[i, j], description="cost per unit",
                        records=[(a, b, c) for (a, b), (_, c) in ARCS.items()])
    dem = gp.Parameter(m, "dem", domain=k, description="demand of commodity",
                       records=[("k1", 10), ("k2", 5)])

    f = gp.Variable(m, "f", type="positive", domain=[k, i, j],
                    description="fraction of the demand of commodity k on the arc")
    f.up[k, arc[i, j]] = 1

    capacity = gp.Equation(m, "capacity", domain=[i, j], description="shared arc capacity")
    capacity[arc[i, j]] = gp.Sum(k, dem[k] * f[k, i, j]) <= cap[i, j]
    balance = gp.Equation(m, "balance", domain=[k, n],
                          description="net outflow: 1 at the source, -1 at the sink, 0 elsewhere")
    balance[k, n] = (gp.Sum(arc[n, j], f[k, n, j]) - gp.Sum(arc[i, n], f[k, i, n])
                     == gp.Number(1).where[src[k, n]] - gp.Number(1).where[snk[k, n]])

    mcf = gp.Model(m, "mcf", equations=[capacity, balance], problem="LP", sense="MIN",
                   objective=gp.Sum((k, arc[i, j]), cost[i, j] * dem[k] * f[k, i, j]))
    mcf.solve()
    return mcf


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    f = model.container["f"].records
    print(f[f["level"] > 1e-6][["k", "i", "j", "level"]])
