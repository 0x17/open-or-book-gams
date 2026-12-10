"""Production Planning with Overtime (open-optimization-or-book, ch. 2).

production_10period with a second, more expensive way to produce:
overtime. Each day's demand can be met from regular production, overtime
or stock. The notebooks set no limit on regular production, so overtime
is never used at the optimum.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_overtime_gurobi.ipynb, production_overtime_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    days = [str(i) for i in range(1, 11)]
    t = gp.Set(m, "t", description="day", records=days)

    d = gp.Parameter(m, "d", domain=t, description="demand",
                     records=list(zip(days, [8, 6, 9, 7, 10, 5, 8, 6, 4, 7])))
    creg = gp.Parameter(m, "creg", domain=t, description="regular production cost per unit",
                        records=list(zip(days, [10, 12, 14, 16, 18, 20, 22, 24, 26, 28])))
    cover = gp.Parameter(m, "cover", domain=t, description="overtime production cost per unit",
                         records=list(zip(days, [16, 18, 20, 22, 24, 26, 28, 30, 32, 34])))
    h = gp.Parameter(m, "h", description="holding cost per unit and day", records=5)
    s0 = gp.Parameter(m, "s0", description="initial inventory", records=0)

    x = gp.Variable(m, "x", type="positive", domain=t, description="units produced in regular time")
    y = gp.Variable(m, "y", type="positive", domain=t, description="units produced in overtime")
    s = gp.Variable(m, "s", type="positive", domain=t, description="inventory at end of day")

    # s[t.lag(1)] is 0 for the first day, where the initial inventory is used instead.
    balance = gp.Equation(m, "balance", domain=t, description="inventory balance")
    balance[t] = s[t.lag(1)] + s0.where[gp.Ord(t) == 1] + x[t] + y[t] == d[t] + s[t]

    production = gp.Model(m, "production", equations=[balance], problem="LP", sense="MIN",
                          objective=gp.Sum(t, creg[t] * x[t] + cover[t] * y[t] + h * s[t]))
    production.solve()
    return production


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    x = model.container["x"].records[["t", "level"]].rename(columns={"level": "regular"})
    y = model.container["y"].records[["t", "level"]].rename(columns={"level": "overtime"})
    s = model.container["s"].records[["t", "level"]].rename(columns={"level": "stock"})
    print(x.merge(y, on="t").merge(s, on="t"))
