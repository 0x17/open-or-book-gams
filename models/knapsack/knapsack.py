"""0/1 Knapsack (open-optimization-or-book, ch. 11).

Choose items of maximum total value whose total weight fits the capacity
of 15 kg. Each item is taken at most once.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack_gurobi.ipynb, knapsack_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    i = gp.Set(m, "i", description="item", records=["1", "2", "3", "4", "5"])

    w = gp.Parameter(m, "w", domain=i, description="weight (kg)",
                     records=[("1", 12), ("2", 2), ("3", 1), ("4", 1), ("5", 4)])
    v = gp.Parameter(m, "v", domain=i, description="value ($)",
                     records=[("1", 4), ("2", 2), ("3", 2), ("4", 1), ("5", 10)])
    cap = gp.Parameter(m, "cap", description="capacity (kg)", records=15)

    x = gp.Variable(m, "x", type="binary", domain=i, description="item is taken")

    capacity = gp.Equation(m, "capacity", description="weight limit")
    capacity[...] = gp.Sum(i, w[i] * x[i]) <= cap

    knapsack = gp.Model(m, "knapsack", equations=[capacity], problem="MIP", sense="MAX",
                        objective=gp.Sum(i, v[i] * x[i]))
    knapsack.solve()
    return knapsack


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total value:", model.objective_value)
    print(model.container["x"].records[["i", "level"]])
