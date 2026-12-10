$title Minimizing Absolute Deviations (open-optimization-or-book, ch. 2)

$onText
Find the x that minimizes the total absolute distance to the points 2, 5
and 9. Each |x - pt(p)| is replaced by a variable dev(p) that must be at
least x - pt(p) and at least pt(p) - x, which keeps the model linear.
The optimal x is the median of the points.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        absolute_value_gurobi.ipynb, absolute_value_pulp.ipynb
$offText

Set p 'point' / 1*3 /;

Parameter pt(p) 'position of the point' / 1 2, 2 5, 3 9 /;

Free Variable
   x 'chosen position'
   z 'total absolute deviation';
Positive Variable dev(p) 'absolute deviation from point p';

Equation
   defdev   'total absolute deviation'
   upper(p) 'dev(p) >= x - pt(p)'
   lower(p) 'dev(p) >= pt(p) - x';

defdev.. z =e= sum(p, dev(p));

upper(p).. x - pt(p) =l= dev(p);

lower(p).. pt(p) - x =l= dev(p);

Model absdev / all /;

solve absdev using lp minimizing z;

display x.l, dev.l, z.l;
