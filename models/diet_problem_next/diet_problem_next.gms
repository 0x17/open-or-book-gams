$title Futuristic Diet, Single Tablet (open-optimization-or-book, ch. 2)

$onText
Blend a single 10 gram tablet from four chemicals at minimum cost so that
it meets the requirements for iron, vitamins B, C and D and calories.
Nutrient content and cost are given per gram of chemical.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        diet_problem_next_gurobi.ipynb, diet_problem_next_pulp.ipynb
$offText

Set
   c 'chemical' / chem1*chem4 /
   n 'nutrient' / Iron, Vitamin_B, Vitamin_C, Vitamin_D, Calories /;

Parameter
   cost(c)   'cost per gram ($)' / chem1 1.25, chem2 1.05, chem3 0.85, chem4 0.65 /
   minreq(n) 'minimum units required'
             / Iron 20, Vitamin_B 25, Vitamin_C 30, Vitamin_D 15, Calories 2000 /;

Scalar mass 'tablet mass (g)' / 10 /;

Table content(n,c) 'units of nutrient per gram'
              chem1  chem2  chem3  chem4
   Iron           6      4      5      3
   Vitamin_B      6      5      2      6
   Vitamin_C      7      4      5      3
   Vitamin_D      4      9      6      2
   Calories    1000    250    850    750;

Positive Variable x(c) 'grams of chemical in the tablet';
Free Variable z 'total cost ($)';

Equation
   defcost   'total cost'
   meet(n)   'nutrient requirement'
   totalmass 'tablet mass';

defcost.. z =e= sum(c, cost(c)*x(c));

meet(n).. sum(c, content(n,c)*x(c)) =g= minreq(n);

totalmass.. sum(c, x(c)) =e= mass;

Model diet / all /;

solve diet using lp minimizing z;

display x.l, z.l;
