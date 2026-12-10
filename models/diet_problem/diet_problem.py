"""Futuristic Diet Problem (open-optimization-or-book, ch. 2).

Buy green, blue, yellow and red tablets at minimum cost so that the diet
contains at least the required units of iron and vitamins B, C and D.
The book states the problem as an LP; the reference notebooks
(diet_problem_gurobi.ipynb, diet_problem_pulp.ipynb) buy whole tablets,
so the tablet counts are integer here as well.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    f = gp.Set(m, "f", description="tablet", records=["green", "blue", "yellow", "red"])
    n = gp.Set(m, "n", description="nutrient",
               records=["Iron", "Vitamin_B", "Vitamin_C", "Vitamin_D"])

    cost = gp.Parameter(m, "cost", domain=f, description="cost per tablet ($)",
                        records=[("green", 1.25), ("blue", 1.05), ("yellow", 0.85), ("red", 0.65)])
    minreq = gp.Parameter(m, "minreq", domain=n, description="minimum units required",
                          records=[("Iron", 20), ("Vitamin_B", 25), ("Vitamin_C", 30), ("Vitamin_D", 15)])
    content = gp.Parameter(m, "content", domain=[n, f], description="units of nutrient per tablet",
                           records=[
                               ("Iron", "green", 6), ("Iron", "blue", 4), ("Iron", "yellow", 5), ("Iron", "red", 3),
                               ("Vitamin_B", "green", 6), ("Vitamin_B", "blue", 5), ("Vitamin_B", "yellow", 2), ("Vitamin_B", "red", 6),
                               ("Vitamin_C", "green", 7), ("Vitamin_C", "blue", 4), ("Vitamin_C", "yellow", 5), ("Vitamin_C", "red", 3),
                               ("Vitamin_D", "green", 4), ("Vitamin_D", "blue", 9), ("Vitamin_D", "yellow", 6), ("Vitamin_D", "red", 2),
                           ])

    x = gp.Variable(m, "x", type="integer", domain=f, description="number of tablets bought")

    meet = gp.Equation(m, "meet", domain=n, description="nutrient requirement")
    meet[n] = gp.Sum(f, content[n, f] * x[f]) >= minreq[n]

    diet = gp.Model(m, "diet", equations=[meet], problem="MIP", sense="MIN",
                    objective=gp.Sum(f, cost[f] * x[f]))
    diet.solve()
    return diet


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    print(model.container["x"].records[["f", "level"]])
