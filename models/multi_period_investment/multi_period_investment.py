"""Multi-Period Capital Investment (open-optimization-or-book, ch. 2).

Start with $50,000 and choose investments over four periods. An investment
made in a period pays out at the start of the next period, and only those
payouts can be spent then. Maximize the payout of the period-4
investments. As in the book's model, money not spent in a period is not
carried forward.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multi_period_investment_gurobi.ipynb, multi_period_investment_pulp.ipynb
"""

import gamspy as gp

# investment: (period, investment required, payout in the next period)
DATA = {"A": (1, 10000, 15000), "B": (1, 20000, 30000), "C": (1, 15000, 22000),
        "D": (2, 12000, 18000), "E": (2, 25000, 35000), "F": (2, 18000, 26000),
        "G": (3, 15000, 20000), "H": (3, 10000, 14000), "I": (3, 20000, 28000),
        "J": (4, 8000, 10000), "K": (4, 16000, 22000), "L": (4, 12000, 16000)}


def main() -> gp.Model:
    m = gp.Container()

    t = gp.Set(m, "t", description="period", records=["1", "2", "3", "4"])
    j = gp.Set(m, "j", description="investment", records=list(DATA))
    jt = gp.Set(m, "jt", domain=[j, t], description="investment j is available in period t",
                records=[(inv, str(per)) for inv, (per, _, _) in DATA.items()])

    cost = gp.Parameter(m, "cost", domain=j, description="investment required ($)",
                        records=[(inv, c) for inv, (_, c, _) in DATA.items()])
    pay = gp.Parameter(m, "pay", domain=j, description="payout in the next period ($)",
                       records=[(inv, p) for inv, (_, _, p) in DATA.items()])
    start = gp.Parameter(m, "start", description="starting capital ($)", records=50000)

    x = gp.Variable(m, "x", type="binary", domain=j, description="make investment j")

    # jt[j, t.lag(1)] selects the investments of the previous period; it is
    # empty for the first period, where the starting capital is available instead.
    budget = gp.Equation(m, "budget", domain=t, description="spending is covered by the cash available")
    budget[t] = (gp.Sum(jt[j, t], cost[j] * x[j])
                 <= start.where[gp.Ord(t) == 1] + gp.Sum(jt[j, t.lag(1)], pay[j] * x[j]))

    invest = gp.Model(m, "invest", equations=[budget], problem="MIP", sense="MAX",
                      objective=gp.Sum(jt[j, t].where[gp.Ord(t) == gp.Card(t)], pay[j] * x[j]))
    invest.solve()
    return invest


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " cash at the end:", model.objective_value)
    x = model.container["x"].records
    print("Chosen:", list(x[x["level"] > 0.5]["j"]))
