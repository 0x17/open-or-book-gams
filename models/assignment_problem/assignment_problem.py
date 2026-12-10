"""Assignment Problem: Hiring for Tasks (open-optimization-or-book, ch. 2).

Assign each of three people to exactly one of three tasks, and each task
to exactly one person, at minimum total cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        assignment_problem_gurobi.ipynb, assignment_problem_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    p = gp.Set(m, "p", description="person", records=["1", "2", "3"])
    t = gp.Set(m, "t", description="task", records=["1", "2", "3"])

    table = [[45, 38, 60],
             [52, 41, 33],
             [27, 49, 56]]
    cost = gp.Parameter(m, "cost", domain=[p, t], description="cost of person p doing task t ($)",
                        records=[(str(i + 1), str(j + 1), c) for i, row in enumerate(table)
                                 for j, c in enumerate(row)])

    x = gp.Variable(m, "x", type="binary", domain=[p, t], description="person p does task t")

    one_task = gp.Equation(m, "oneTask", domain=p, description="each person gets one task")
    one_task[p] = gp.Sum(t, x[p, t]) == 1
    one_person = gp.Equation(m, "onePerson", domain=t, description="each task gets one person")
    one_person[t] = gp.Sum(p, x[p, t]) == 1

    assign = gp.Model(m, "assign", equations=[one_task, one_person], problem="MIP", sense="MIN",
                      objective=gp.Sum((p, t), cost[p, t] * x[p, t]))
    assign.solve()
    return assign


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    x = model.container["x"].records
    print(x[x["level"] > 0.5][["p", "t"]])
