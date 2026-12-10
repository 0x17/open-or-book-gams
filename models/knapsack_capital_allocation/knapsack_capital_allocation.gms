$title Capital Investment as a Knapsack (open-optimization-or-book, ch. 2)

$onText
Choose the projects with the largest total projected return whose total
investment stays within the available capital of $100,000.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack-capital-allocation-gurobi.ipynb, knapsack-capital-allocation-pulp.ipynb
$offText

Set j 'project' / A*E /;

Parameter
   invest(j) 'investment required ($)'
             / A 20000, B 30000, C 50000, D 10000, E 40000 /
   ret(j)    'projected return ($)'
             / A 30000, B 40000, C 75000, D 15000, E 60000 /;

Scalar capital 'available capital ($)' / 100000 /;

Binary Variable x(j) 'project is funded';
Free Variable z 'total projected return ($)';

Equation
   defreturn 'total projected return'
   budget    'capital limit';

defreturn.. z =e= sum(j, ret(j)*x(j));

budget.. sum(j, invest(j)*x(j)) =l= capital;

Model allocation / all /;

solve allocation using mip maximizing z;

display x.l, z.l;
