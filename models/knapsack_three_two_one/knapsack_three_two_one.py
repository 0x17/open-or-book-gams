"""Camping Trip Knapsack (open-optimization-or-book, ch. 2).

Pack the camping items of largest total value whose total weight is at
most 20. Each item is packed at most once.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack-three-two-one-gurobi.ipynb, knapsack-three-two-one-pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    items = ["A", "B", "C", "D", "E", "F", "G", "H"]
    i = gp.Set(m, "i", description="item", records=items)

    w = gp.Parameter(m, "w", domain=i, description="weight",
                     records=list(zip(items, [4, 2, 3, 1, 5, 1, 4, 0.5])))
    v = gp.Parameter(m, "v", domain=i, description="value",
                     records=list(zip(items, [10, 9, 8, 7, 9, 6, 5, 7])))
    cap = gp.Parameter(m, "cap", description="weight limit", records=20)

    x = gp.Variable(m, "x", type="binary", domain=i, description="item is packed")

    capacity = gp.Equation(m, "capacity", description="weight limit")
    capacity[...] = gp.Sum(i, w[i] * x[i]) <= cap

    camping = gp.Model(m, "camping", equations=[capacity], problem="MIP", sense="MAX",
                       objective=gp.Sum(i, v[i] * x[i]))
    camping.solve()
    return camping


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total value:", model.objective_value)
    print(model.container["x"].records[["i", "level"]])
