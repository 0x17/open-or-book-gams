"""Capital Investment as a Knapsack (open-optimization-or-book, ch. 2).

Choose the projects with the largest total projected return whose total
investment stays within the available capital of $100,000.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack-capital-allocation-gurobi.ipynb, knapsack-capital-allocation-pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    j = gp.Set(m, "j", description="project", records=["A", "B", "C", "D", "E"])

    invest = gp.Parameter(m, "invest", domain=j, description="investment required ($)",
                          records=[("A", 20000), ("B", 30000), ("C", 50000), ("D", 10000), ("E", 40000)])
    ret = gp.Parameter(m, "ret", domain=j, description="projected return ($)",
                       records=[("A", 30000), ("B", 40000), ("C", 75000), ("D", 15000), ("E", 60000)])
    capital = gp.Parameter(m, "capital", description="available capital ($)", records=100000)

    x = gp.Variable(m, "x", type="binary", domain=j, description="project is funded")

    budget = gp.Equation(m, "budget", description="capital limit")
    budget[...] = gp.Sum(j, invest[j] * x[j]) <= capital

    allocation = gp.Model(m, "allocation", equations=[budget], problem="MIP", sense="MAX",
                          objective=gp.Sum(j, ret[j] * x[j]))
    allocation.solve()
    return allocation


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total projected return:", model.objective_value)
    print(model.container["x"].records[["j", "level"]])
