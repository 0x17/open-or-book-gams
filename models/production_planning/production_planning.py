"""Production Planning with Inventory (open-optimization-or-book, ch. 2).

Produce enough to meet each day's demand at minimum cost. Production cost
differs per day, and units made early can be stored at a holding cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_planning_gurobi.ipynb, production_planning_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    t = gp.Set(m, "t", description="day", records=["1", "2"])

    d = gp.Parameter(m, "d", domain=t, description="demand", records=[("1", 10), ("2", 4)])
    c = gp.Parameter(m, "c", domain=t, description="production cost per unit",
                     records=[("1", 10), ("2", 16)])
    h = gp.Parameter(m, "h", description="holding cost per unit and day", records=5)
    s0 = gp.Parameter(m, "s0", description="initial inventory", records=0)

    x = gp.Variable(m, "x", type="positive", domain=t, description="units produced")
    s = gp.Variable(m, "s", type="positive", domain=t, description="inventory at end of day")

    # s[t.lag(1)] is 0 for the first day (lag beyond the set start), so the
    # initial inventory is added there instead, restricted with .where.
    balance = gp.Equation(m, "balance", domain=t, description="inventory balance")
    balance[t] = s[t.lag(1)] + s0.where[gp.Ord(t) == 1] + x[t] == d[t] + s[t]

    production = gp.Model(m, "production", equations=[balance], problem="LP", sense="MIN",
                          objective=gp.Sum(t, c[t] * x[t] + h * s[t]))
    production.solve()
    return production


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    print(model.container["x"].records[["t", "level"]])
    print(model.container["s"].records[["t", "level"]])
