$title Camping Trip Knapsack (open-optimization-or-book, ch. 2)

$onText
Pack the camping items of largest total value whose total weight is at
most 20. Each item is packed at most once.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        knapsack-three-two-one-gurobi.ipynb, knapsack-three-two-one-pulp.ipynb
$offText

Set i 'item' / A*H /;

Parameter
   w(i) 'weight' / A 4, B 2, C 3, D 1, E 5, F 1, G 4, H 0.5 /
   v(i) 'value'  / A 10, B 9, C 8, D 7, E 9, F 6, G 5, H 7 /;

Scalar cap 'weight limit' / 20 /;

Binary Variable x(i) 'item is packed';
Free Variable z 'total value';

Equation
   defvalue 'total value'
   capacity 'weight limit';

defvalue.. z =e= sum(i, v(i)*x(i));

capacity.. sum(i, w(i)*x(i)) =l= cap;

Model camping / all /;

solve camping using mip maximizing z;

display x.l, z.l;
