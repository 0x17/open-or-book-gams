"""Bakery Production (open-optimization-or-book, ch. 2).

Decide how many cakes, cookies and muffins to bake per day for maximum
profit, given the available flour, sugar and baking time. Whole baked
goods only; make x a positive variable for the LP version.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        bakery_production_gurobi.ipynb, bakery_production_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    g = gp.Set(m, "g", description="baked good", records=["cakes", "cookies", "muffins"])
    r = gp.Set(m, "r", description="resource", records=["flour", "sugar", "time"])

    profit = gp.Parameter(m, "profit", domain=g, description="profit per item ($)",
                          records=[("cakes", 6), ("cookies", 1.5), ("muffins", 2.5)])
    avail = gp.Parameter(m, "avail", domain=r, description="available per day",
                         records=[("flour", 4800), ("sugar", 2060), ("time", 480)])
    use = gp.Parameter(m, "use", domain=[r, g], description="resource use per item (g, g, minutes)",
                       records=[
                           ("flour", "cakes", 500), ("flour", "cookies", 100), ("flour", "muffins", 200),
                           ("sugar", "cakes", 200), ("sugar", "cookies", 50), ("sugar", "muffins", 80),
                           ("time", "cakes", 60), ("time", "cookies", 10), ("time", "muffins", 20),
                       ])

    x = gp.Variable(m, "x", type="integer", domain=g, description="items baked per day")

    limit = gp.Equation(m, "limit", domain=r, description="resource availability")
    limit[r] = gp.Sum(g, use[r, g] * x[g]) <= avail[r]

    bakery = gp.Model(m, "bakery", equations=[limit], problem="MIP", sense="MAX",
                      objective=gp.Sum(g, profit[g] * x[g]))
    bakery.solve()
    return bakery


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total profit:", model.objective_value)
    print(model.container["x"].records[["g", "level"]])
