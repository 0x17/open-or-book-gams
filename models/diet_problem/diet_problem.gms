$title Futuristic Diet Problem (open-optimization-or-book, ch. 2)

$onText
Buy green, blue, yellow and red tablets at minimum cost so that the diet
contains at least the required units of iron and vitamins B, C and D.
The book states the problem as an LP; the reference notebooks
(diet_problem_gurobi.ipynb, diet_problem_pulp.ipynb) buy whole tablets,
so the tablet counts are integer here as well.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
$offText

Set
   f 'tablet' / green, blue, yellow, red /
   n 'nutrient' / Iron, Vitamin_B, Vitamin_C, Vitamin_D /;

Parameter
   cost(f) 'cost per tablet ($)' / green 1.25, blue 1.05, yellow 0.85, red 0.65 /
   minreq(n) 'minimum units required' / Iron 20, Vitamin_B 25, Vitamin_C 30, Vitamin_D 15 /;

Table content(n,f) 'units of nutrient per tablet'
              green  blue  yellow  red
   Iron           6     4       5    3
   Vitamin_B      6     5       2    6
   Vitamin_C      7     4       5    3
   Vitamin_D      4     9       6    2;

Integer Variable x(f) 'number of tablets bought';
Free Variable z 'total cost ($)';

Equation
   defcost 'total cost'
   meet(n) 'nutrient requirement';

defcost.. z =e= sum(f, cost(f)*x(f));

meet(n).. sum(f, content(n,f)*x(f)) =g= minreq(n);

Model diet / all /;

solve diet using mip minimizing z;

display x.l, z.l;
