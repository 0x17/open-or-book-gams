"""Futuristic Diet, Single Tablet (open-optimization-or-book, ch. 2).

Blend a single 10 gram tablet from four chemicals at minimum cost so that
it meets the requirements for iron, vitamins B, C and D and calories.
Nutrient content and cost are given per gram of chemical.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        diet_problem_next_gurobi.ipynb, diet_problem_next_pulp.ipynb
"""

import gamspy as gp


def main() -> gp.Model:
    m = gp.Container()

    chems = ["chem1", "chem2", "chem3", "chem4"]
    c = gp.Set(m, "c", description="chemical", records=chems)
    n = gp.Set(m, "n", description="nutrient",
               records=["Iron", "Vitamin_B", "Vitamin_C", "Vitamin_D", "Calories"])

    cost = gp.Parameter(m, "cost", domain=c, description="cost per gram ($)",
                        records=list(zip(chems, [1.25, 1.05, 0.85, 0.65])))
    minreq = gp.Parameter(m, "minreq", domain=n, description="minimum units required",
                          records=[("Iron", 20), ("Vitamin_B", 25), ("Vitamin_C", 30),
                                   ("Vitamin_D", 15), ("Calories", 2000)])
    mass = gp.Parameter(m, "mass", description="tablet mass (g)", records=10)

    table = {"Iron": [6, 4, 5, 3], "Vitamin_B": [6, 5, 2, 6], "Vitamin_C": [7, 4, 5, 3],
             "Vitamin_D": [4, 9, 6, 2], "Calories": [1000, 250, 850, 750]}
    content = gp.Parameter(m, "content", domain=[n, c], description="units of nutrient per gram",
                           records=[(nut, ch, val) for nut, row in table.items()
                                    for ch, val in zip(chems, row)])

    x = gp.Variable(m, "x", type="positive", domain=c, description="grams of chemical in the tablet")

    meet = gp.Equation(m, "meet", domain=n, description="nutrient requirement")
    meet[n] = gp.Sum(c, content[n, c] * x[c]) >= minreq[n]
    totalmass = gp.Equation(m, "totalmass", description="tablet mass")
    totalmass[...] = gp.Sum(c, x[c]) == mass

    diet = gp.Model(m, "diet", equations=[meet, totalmass], problem="LP", sense="MIN",
                    objective=gp.Sum(c, cost[c] * x[c]))
    diet.solve()
    return diet


if __name__ == "__main__":
    model = main()
    print("Status:", model.status, " total cost:", model.objective_value)
    print(model.container["x"].records[["c", "level"]])
