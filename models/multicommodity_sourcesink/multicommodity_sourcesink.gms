$title Source-Sink Multi-Commodity Flow (open-optimization-or-book, ch. 2)

$onText
The fractional formulation of multi-commodity flow: each commodity k has a
source, a sink and a demand, and f(k,i,j) is the fraction of that demand
routed over arc (i,j). One unit of fraction leaves the source and arrives
at the sink; the arc capacities hold for the actual flow dem(k)*f(k,i,j).

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multicommodity_sourcesink_gurobi.ipynb, multicommodity_sourcesink_pulp.ipynb
$offText

Set
   n 'node'      / 1*4 /
   k 'commodity' / k1, k2 /;
Alias (n,i,j);

Set
   arc(i,j) 'arc'                / 1.(2,3), 2.(3,4), 3.4 /
   src(k,n) 'source of commodity' / (k1,k2).1 /
   snk(k,n) 'sink of commodity'   / (k1,k2).4 /;

Parameter
   cap(i,j)  'arc capacity'      / 1.2 10, 1.3 8, 2.3 4, 2.4 7, 3.4 9 /
   cost(i,j) 'cost per unit'     / 1.2  1, 1.3 2, 2.3 1, 2.4 3, 3.4 1 /
   dem(k)    'demand of commodity' / k1 10, k2 5 /;

Positive Variable f(k,i,j) 'fraction of the demand of commodity k on the arc';
Free Variable z 'total cost';

f.up(k,arc) = 1;

Equation
   defcost       'total cost'
   capacity(i,j) 'shared arc capacity'
   balance(k,n)  'net outflow: 1 at the source, -1 at the sink, 0 elsewhere';

defcost.. z =e= sum((k,arc(i,j)), cost(i,j)*dem(k)*f(k,i,j));

capacity(arc(i,j)).. sum(k, dem(k)*f(k,i,j)) =l= cap(i,j);

balance(k,n).. sum(arc(n,j), f(k,n,j)) - sum(arc(i,n), f(k,i,n)) =e= 1$src(k,n) - 1$snk(k,n);

Model mcf / all /;

solve mcf using lp minimizing z;

display f.l, z.l;
