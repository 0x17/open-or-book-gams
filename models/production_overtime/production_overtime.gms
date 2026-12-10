$title Production Planning with Overtime (open-optimization-or-book, ch. 2)

$onText
production_10period with a second, more expensive way to produce:
overtime. Each day's demand can be met from regular production, overtime
or stock. The notebooks set no limit on regular production, so overtime
is never used at the optimum.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_overtime_gurobi.ipynb, production_overtime_pulp.ipynb
$offText

Set t 'day' / 1*10 /;

Parameter
   d(t)    'demand'
           / 1 8, 2 6, 3 9, 4 7, 5 10, 6 5, 7 8, 8 6, 9 4, 10 7 /
   creg(t) 'regular production cost per unit'
           / 1 10, 2 12, 3 14, 4 16, 5 18, 6 20, 7 22, 8 24, 9 26, 10 28 /
   cover(t) 'overtime production cost per unit'
           / 1 16, 2 18, 3 20, 4 22, 5 24, 6 26, 7 28, 8 30, 9 32, 10 34 /;

Scalar
   h  'holding cost per unit and day' / 5 /
   s0 'initial inventory'             / 0 /;

Positive Variable
   x(t) 'units produced in regular time'
   y(t) 'units produced in overtime'
   s(t) 'inventory at end of day';
Free Variable z 'total cost';

Equation
   defcost    'total cost'
   balance(t) 'inventory balance';

defcost.. z =e= sum(t, creg(t)*x(t) + cover(t)*y(t) + h*s(t));

* s(t-1) is 0 for the first day, where the initial inventory is used instead.
balance(t).. s(t-1) + s0$(ord(t) = 1) + x(t) + y(t) =e= d(t) + s(t);

Model production / all /;

solve production using lp minimizing z;

display x.l, y.l, s.l, z.l;
