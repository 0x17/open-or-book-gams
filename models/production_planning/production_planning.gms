$title Production Planning with Inventory (open-optimization-or-book, ch. 2)

$onText
Produce enough to meet each day's demand at minimum cost. Production cost
differs per day, and units made early can be stored at a holding cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        production_planning_gurobi.ipynb, production_planning_pulp.ipynb
$offText

Set t 'day' / 1*2 /;

Parameter
   d(t) 'demand'                   / 1 10, 2  4 /
   c(t) 'production cost per unit' / 1 10, 2 16 /;

Scalar
   h  'holding cost per unit and day' / 5 /
   s0 'initial inventory'             / 0 /;

Positive Variable
   x(t) 'units produced'
   s(t) 'inventory at end of day';
Free Variable z 'total cost';

Equation
   defcost    'total cost'
   balance(t) 'inventory balance';

defcost.. z =e= sum(t, c(t)*x(t) + h*s(t));

* s(t-1) is 0 for the first day (lag beyond the set start), so the initial
* inventory is added there instead via the $(ord(t) = 1) condition.
balance(t).. s(t-1) + s0$(ord(t) = 1) + x(t) =e= d(t) + s(t);

Model production / all /;

solve production using lp minimizing z;

display x.l, s.l, z.l;
