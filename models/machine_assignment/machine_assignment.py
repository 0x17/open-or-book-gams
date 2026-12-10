"""Machine Assignment (open-optimization-or-book, ch. 2).

Assign one job to each of four machines, and one machine to each job, at
minimum total cost. The notebooks number machines and jobs from 0; here
they are m1-m4 and j1-j4.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        machine_assignment_gurobi.ipynb, machine_assignment_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    machines = ["m1", "m2", "m3", "m4"]
    jobs = ["j1", "j2", "j3", "j4"]
    i = gp.Set(m, "i", description="machine", records=machines)
    j = gp.Set(m, "j", description="job", records=jobs)

    table = [[9, 2, 7, 8],
             [6, 4, 3, 7],
             [5, 8, 1, 8],
             [7, 6, 9, 4]]
    cost = gp.Parameter(m, "cost", domain=[i, j], description="cost of machine i doing job j",
                        records=[(mach, job, c) for mach, row in zip(machines, table)
                                 for job, c in zip(jobs, row)])

    x = gp.Variable(m, "x", type="binary", domain=[i, j], description="machine i does job j")

    one_machine = gp.Equation(m, "oneMachine", domain=j, description="each job gets one machine")
    one_machine[j] = gp.Sum(i, x[i, j]) == 1
    one_job = gp.Equation(m, "oneJob", domain=i, description="each machine gets one job")
    one_job[i] = gp.Sum(j, x[i, j]) == 1

    assign = gp.Model(m, "assign", equations=[one_machine, one_job], problem="MIP", sense="MIN",
                      objective=gp.Sum((i, j), cost[i, j] * x[i, j]))
    assign.solve()
    return assign


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    x = model.container["x"].records
    print(x[x["level"] > 0.5][["i", "j"]])
