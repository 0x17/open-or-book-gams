"""Production Planning over 10 Periods (open-optimization-or-book, ch. 2).

The ten-day version of production_planning: meet each day's demand at
minimum production plus holding cost, starting with 5 units in stock.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_10period_gurobi.ipynb, production_10period_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    days = [str(i) for i in range(1, 11)]
    t = gp.Set(m, "t", description="day", records=days)

    d = gp.Parameter(m, "d", domain=t, description="demand",
                     records=list(zip(days, [8, 6, 9, 7, 10, 5, 8, 6, 4, 7])))
    c = gp.Parameter(m, "c", domain=t, description="production cost per unit",
                     records=list(zip(days, [10, 12, 14, 16, 18, 20, 22, 24, 26, 28])))
    h = gp.Parameter(m, "h", description="holding cost per unit and day", records=5)
    s0 = gp.Parameter(m, "s0", description="initial inventory", records=5)

    x = gp.Variable(m, "x", type="positive", domain=t, description="units produced")
    s = gp.Variable(m, "s", type="positive", domain=t, description="inventory at end of day")

    # s[t.lag(1)] is 0 for the first day, where the initial inventory is used instead.
    balance = gp.Equation(m, "balance", domain=t, description="inventory balance")
    balance[t] = s[t.lag(1)] + s0.where[gp.Ord(t) == 1] + x[t] == d[t] + s[t]

    production = gp.Model(m, "production", equations=[balance], problem="LP", sense="MIN",
                          objective=gp.Sum(t, c[t] * x[t] + h * s[t]))
    production.solve()
    return production


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    x = model.container["x"].records[["t", "level"]]
    s = model.container["s"].records[["t", "level"]]
    print(x.merge(s, on="t", suffixes=("_produce", "_stock")))
