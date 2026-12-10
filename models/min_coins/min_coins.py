"""Minimum Number of Coins (open-optimization-or-book, ch. 11).

Pay exactly 83 cents with as few pennies, nickels, dimes and quarters as
possible.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        min_coins_gurobi.ipynb, min_coins_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    k = gp.Set(m, "k", description="coin", records=["penny", "nickel", "dime", "quarter"])

    val = gp.Parameter(m, "val", domain=k, description="value (cents)",
                       records=[("penny", 1), ("nickel", 5), ("dime", 10), ("quarter", 25)])
    amount = gp.Parameter(m, "amount", description="amount to pay (cents)", records=83)

    x = gp.Variable(m, "x", type="integer", domain=k, description="number of coins used")

    pay = gp.Equation(m, "pay", description="pay the exact amount")
    pay[...] = gp.Sum(k, val[k] * x[k]) == amount

    coins = gp.Model(m, "coins", equations=[pay], problem="MIP", sense="MIN",
                     objective=gp.Sum(k, x[k]))
    coins.solve()
    return coins


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total coins:", model.objective_value)
    print(model.container["x"].records[["k", "level"]])
