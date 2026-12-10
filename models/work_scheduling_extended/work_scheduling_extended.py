"""LP Burger with Part-Time Workers (open-optimization-or-book, ch. 2).

Extends work_scheduling: besides full-time employees (five consecutive
days) there may be at most two part-time workers (two consecutive days).
As in the book, the objective is the total number of worker-days, so each
shift type is weighted with its length.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        work_scheduling_extended_gurobi.ipynb, work_scheduling_extended_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    d = gp.Set(m, "d", description="day", records=days)
    k = gp.Set(m, "k", description="shift type", records=["full", "part"])
    dd = gp.Alias(m, "dd", d)

    req = gp.Parameter(m, "req", domain=d, description="employees required",
                       records=list(zip(days, [6, 4, 5, 4, 3, 7, 7])))
    length = gp.Parameter(m, "len", domain=k, description="shift length (days)",
                          records=[("full", 5), ("part", 2)])
    maxcnt = gp.Parameter(m, "maxcnt", domain=k, description="maximum number of workers",
                          records=[("part", 2)])

    # works[k, d, dd]: a worker of type k starting on day dd works on day d.
    # The mod() makes the week circular.
    works = gp.Set(m, "works", domain=[k, d, dd],
                   description="type-k worker starting on dd works on d")
    works[k, d, dd] = gp.math.mod(gp.Ord(d) - gp.Ord(dd) + gp.Card(d), gp.Card(d)) < length[k]

    x = gp.Variable(m, "x", type="integer", domain=[k, d],
                    description="workers of type k starting on day d")

    staff = gp.Equation(m, "staff", domain=d, description="staffing requirement")
    staff[d] = gp.Sum(works[k, d, dd], x[k, dd]) >= req[d]
    # Only defined for shift types with a limit (maxcnt[k] > 0).
    limit = gp.Equation(m, "limit", domain=k, description="limit on the number of workers of a type")
    limit[k].where[maxcnt[k]] = gp.Sum(d, x[k, d]) <= maxcnt[k]

    burger = gp.Model(m, "burger", equations=[staff, limit], problem="MIP", sense="MIN",
                      objective=gp.Sum((k, d), length[k] * x[k, d]))
    burger.solve()
    return burger


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total worker-days:", model.objective_value)
    x = model.container["x"].records
    print(x[x["level"] > 0.5][["k", "d", "level"]])
