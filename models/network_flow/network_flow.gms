$title Minimum-Cost Network Flow (open-optimization-or-book, ch. 2)

$onText
Ship goods from two warehouses to two stores at minimum cost. Each route
has a cost per unit and a capacity; warehouses cannot ship more than their
supply and each store receives exactly its demand.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        network_flow_gurobi.ipynb, network_flow_pulp.ipynb
$offText

Set
   w 'warehouse' / W1, W2 /
   s 'store'     / S1, S2 /;

Parameter
   supply(w) 'units available'  / W1 20, W2 30 /
   demand(s) 'units required'   / S1 25, S2 25 /;

Table cost(w,s) 'cost per unit shipped'
         S1  S2
   W1     4   6
   W2     5   2;

Table cap(w,s) 'route capacity'
         S1  S2
   W1    15  10
   W2    20  20;

Positive Variable x(w,s) 'units shipped';
Free Variable z 'total cost';

x.up(w,s) = cap(w,s);

Equation
   defcost   'total cost'
   ship(w)   'supply limit'
   receive(s) 'demand';

defcost.. z =e= sum((w,s), cost(w,s)*x(w,s));

ship(w).. sum(s, x(w,s)) =l= supply(w);

receive(s).. sum(w, x(w,s)) =e= demand(s);

Model mincost / all /;

solve mincost using lp minimizing z;

display x.l, z.l;
