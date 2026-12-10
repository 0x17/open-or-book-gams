$title 0/1 Knapsack (open-optimization-or-book, ch. 11)

$onText
Choose items of maximum total value whose total weight fits the capacity
of 15 kg. Each item is taken at most once.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack_gurobi.ipynb, knapsack_pulp.ipynb
$offText

Set i 'item' / 1*5 /;

Parameter
   w(i) 'weight (kg)' / 1 12, 2 2, 3 1, 4 1, 5  4 /
   v(i) 'value ($)'   / 1  4, 2 2, 3 2, 4 1, 5 10 /;

Scalar cap 'capacity (kg)' / 15 /;

Binary Variable x(i) 'item is taken';
Free Variable z 'total value ($)';

Equation
   defvalue 'total value'
   capacity 'weight limit';

defvalue.. z =e= sum(i, v(i)*x(i));

capacity.. sum(i, w(i)*x(i)) =l= cap;

Model knapsack / all /;

solve knapsack using mip maximizing z;

display x.l, z.l;
