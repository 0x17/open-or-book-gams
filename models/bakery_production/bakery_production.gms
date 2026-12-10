$title Bakery Production (open-optimization-or-book, ch. 2)

$onText
Decide how many cakes, cookies and muffins to bake per day for maximum
profit, given the available flour, sugar and baking time. Whole baked
goods only; relax x to a positive variable for the LP version.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        bakery_production_gurobi.ipynb, bakery_production_pulp.ipynb
$offText

Set
   g 'baked good' / cakes, cookies, muffins /
   r 'resource'   / flour, sugar, time /;

Parameter
   profit(g) 'profit per item ($)'     / cakes 6, cookies 1.5, muffins 2.5 /
   avail(r)  'available per day'       / flour 4800, sugar 2060, time 480 /;

Table use(r,g) 'resource use per item (g, g, minutes)'
           cakes  cookies  muffins
   flour     500      100      200
   sugar     200       50       80
   time       60       10       20;

Integer Variable x(g) 'items baked per day';
Free Variable z 'total profit ($)';

Equation
   defprofit 'total profit'
   limit(r)  'resource availability';

defprofit.. z =e= sum(g, profit(g)*x(g));

limit(r).. sum(g, use(r,g)*x(g)) =l= avail(r);

Model bakery / all /;

solve bakery using mip maximizing z;

display x.l, z.l;
