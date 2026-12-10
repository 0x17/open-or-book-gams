"""Minimizing Absolute Deviations (open-optimization-or-book, ch. 2).

Find the x that minimizes the total absolute distance to the points 2, 5
and 9. Each |x - pt(p)| is replaced by a variable dev(p) that must be at
least x - pt(p) and at least pt(p) - x, which keeps the model linear.
The optimal x is the median of the points.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        absolute_value_gurobi.ipynb, absolute_value_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    p = gp.Set(m, "p", description="point", records=["1", "2", "3"])

    pt = gp.Parameter(m, "pt", domain=p, description="position of the point",
                      records=[("1", 2), ("2", 5), ("3", 9)])

    x = gp.Variable(m, "x", type="free", description="chosen position")
    dev = gp.Variable(m, "dev", type="positive", domain=p,
                      description="absolute deviation from point p")

    upper = gp.Equation(m, "upper", domain=p, description="dev(p) >= x - pt(p)")
    upper[p] = x - pt[p] <= dev[p]
    lower = gp.Equation(m, "lower", domain=p, description="dev(p) >= pt(p) - x")
    lower[p] = pt[p] - x <= dev[p]

    absdev = gp.Model(m, "absdev", equations=[upper, lower], problem="LP", sense="MIN",
                      objective=gp.Sum(p, dev[p]))
    absdev.solve()
    return absdev


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total absolute deviation:", model.objective_value)
    print("x =", model.container["x"].toValue())
