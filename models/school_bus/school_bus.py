"""School Bus Assignment (open-optimization-or-book, ch. 2).

Assign each of five buses to exactly one of five schools, and each school
to exactly one bus, at minimum total fuel cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        school_bus_gurobi.ipynb, school_bus_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    buses = ["1", "2", "3", "4", "5"]
    schools = ["A", "B", "C", "D", "E"]
    b = gp.Set(m, "b", description="bus", records=buses)
    s = gp.Set(m, "s", description="school", records=schools)

    table = [[50, 80, 60, 90, 100],
             [60, 85, 55, 70, 110],
             [75, 65, 50, 85, 90],
             [70, 90, 55, 80, 95],
             [80, 70, 60, 75, 85]]
    cost = gp.Parameter(m, "cost", domain=[b, s], description="fuel cost of bus b serving school s",
                        records=[(bus, school, c) for bus, row in zip(buses, table)
                                 for school, c in zip(schools, row)])

    x = gp.Variable(m, "x", type="binary", domain=[b, s], description="bus b serves school s")

    one_school = gp.Equation(m, "oneSchool", domain=b, description="each bus serves one school")
    one_school[b] = gp.Sum(s, x[b, s]) == 1
    one_bus = gp.Equation(m, "oneBus", domain=s, description="each school is served by one bus")
    one_bus[s] = gp.Sum(b, x[b, s]) == 1

    bus = gp.Model(m, "bus", equations=[one_school, one_bus], problem="MIP", sense="MIN",
                   objective=gp.Sum((b, s), cost[b, s] * x[b, s]))
    bus.solve()
    return bus


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total fuel cost:", model.objective_value)
    x = model.container["x"].records
    print(x[x["level"] > 0.5][["b", "s"]])
