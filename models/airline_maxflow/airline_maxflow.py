"""Airline Transfer Network, Maximum Flow (open-optimization-or-book, ch. 2).

Send as many passengers as possible from s to t through a network of
flights with limited seats. Every airport except s and t passes on all
passengers it receives.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        airline_maxflow_gurobi.ipynb, airline_maxflow_pulp.ipynb
"""

import gamspy as gp

# flight: seats
CAP = {("s", "a"): 4, ("s", "b"): 2, ("s", "c"): 8, ("a", "c"): 5, ("a", "d"): 2, ("b", "c"): 6,
       ("b", "e"): 9, ("c", "d"): 1, ("c", "e"): 3, ("c", "t"): 4, ("d", "e"): 7, ("e", "t"): 5}


def main() -> gp.Model:
    m = gp.Container()

    n = gp.Set(m, "n", description="airport", records=["s", "a", "b", "c", "d", "e", "t"])
    src = gp.Set(m, "src", domain=n, description="source", records=["s"])
    snk = gp.Set(m, "snk", domain=n, description="sink", records=["t"])
    i = gp.Alias(m, "i", n)
    j = gp.Alias(m, "j", n)
    arc = gp.Set(m, "arc", domain=[i, j], description="flight", records=list(CAP))

    cap = gp.Parameter(m, "cap", domain=[i, j], description="seats on the flight",
                       records=[(a, b, c) for (a, b), c in CAP.items()])

    x = gp.Variable(m, "x", type="positive", domain=[i, j], description="passengers on the flight")
    x.up[arc[i, j]] = cap[i, j]

    balance = gp.Equation(m, "balance", domain=n, description="flow conservation at transfer airports")
    balance[n].where[~src[n] & ~snk[n]] = gp.Sum(arc[n, j], x[n, j]) == gp.Sum(arc[i, n], x[i, n])

    maxflow = gp.Model(m, "maxflow", equations=[balance], problem="LP", sense="MAX",
                       objective=gp.Sum(arc[i, j].where[src[i]], x[i, j]))
    maxflow.solve()
    return maxflow


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " max flow:", model.objective_value)
    x = model.container["x"].records
    print(x[x["level"] > 0][["i", "j", "level"]])
