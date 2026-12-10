"""LP Burger Work Scheduling (open-optimization-or-book, ch. 2).

Every employee works five consecutive days, and the week wraps around
(starting on Saturday means working Saturday to Wednesday). Find the
minimum number of employees, by start day, that meets each day's staffing
requirement.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        work_scheduling_gurobi.ipynb, work_scheduling_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    d = gp.Set(m, "d", description="day", records=days)
    dd = gp.Alias(m, "dd", d)

    req = gp.Parameter(m, "req", domain=d, description="employees required",
                       records=list(zip(days, [6, 4, 5, 4, 3, 7, 7])))
    length = gp.Parameter(m, "len", description="shift length (days)", records=5)

    # works[d, dd]: an employee starting on day dd works on day d. The mod()
    # makes the week circular.
    works = gp.Set(m, "works", domain=[d, dd], description="employee starting on dd works on d")
    works[d, dd] = gp.math.mod(gp.Ord(d) - gp.Ord(dd) + gp.Card(d), gp.Card(d)) < length

    x = gp.Variable(m, "x", type="integer", domain=d, description="employees starting on day d")

    staff = gp.Equation(m, "staff", domain=d, description="staffing requirement")
    staff[d] = gp.Sum(works[d, dd], x[dd]) >= req[d]

    burger = gp.Model(m, "burger", equations=[staff], problem="MIP", sense="MIN",
                      objective=gp.Sum(d, x[d]))
    burger.solve()
    return burger


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total employees:", model.objective_value)
    print(model.container["x"].records[["d", "level"]])
