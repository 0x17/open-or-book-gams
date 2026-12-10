$title Production Planning over 10 Periods (open-optimization-or-book, ch. 2)

$onText
The ten-day version of production_planning: meet each day's demand at
minimum production plus holding cost, starting with 5 units in stock.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_10period_gurobi.ipynb, production_10period_pulp.ipynb
$offText

Set t 'day' / 1*10 /;

Parameter
   d(t) 'demand'
        / 1 8, 2 6, 3 9, 4 7, 5 10, 6 5, 7 8, 8 6, 9 4, 10 7 /
   c(t) 'production cost per unit'
        / 1 10, 2 12, 3 14, 4 16, 5 18, 6 20, 7 22, 8 24, 9 26, 10 28 /;

Scalar
   h  'holding cost per unit and day' / 5 /
   s0 'initial inventory'             / 5 /;

Positive Variable
   x(t) 'units produced'
   s(t) 'inventory at end of day';
Free Variable z 'total cost';

Equation
   defcost    'total cost'
   balance(t) 'inventory balance';

defcost.. z =e= sum(t, c(t)*x(t) + h*s(t));

* s(t-1) is 0 for the first day, where the initial inventory is used instead.
balance(t).. s(t-1) + s0$(ord(t) = 1) + x(t) =e= d(t) + s(t);

Model production / all /;

solve production using lp minimizing z;

display x.l, s.l, z.l;
