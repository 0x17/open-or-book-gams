$title Multi-Commodity Network Flow (open-optimization-or-book, ch. 2)

$onText
Route two commodities from node 1 to node 4 at minimum cost. Each
commodity has its own cost per arc, and the commodities share the arc
capacities. dem(n,k) is negative for supply and positive for demand.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multicommodity_flow_gurobi.ipynb, multicommodity_flow_pulp.ipynb
$offText

Set
   n 'node'      / 1*4 /
   k 'commodity' / k1, k2 /;
Alias (n,i,j);

Set arc(i,j) 'arc' / 1.(2,3), (2,3).4 /;

Parameter cap(i,j) 'arc capacity' / 1.2 20, 1.3 15, 2.4 25, 3.4 20 /;

Table cost(i,j,k) 'cost per unit of commodity k on the arc'
         k1  k2
   1.2    2   3
   1.3    3   2
   2.4    1   2
   3.4    2   1;

Table dem(n,k) 'demand (negative: supply)'
       k1  k2
   1  -10  -5
   4   10   5;

Positive Variable f(i,j,k) 'flow of commodity k on the arc';
Free Variable z 'total cost';

Equation
   defcost      'total cost'
   capacity(i,j) 'shared arc capacity'
   balance(n,k)  'flow conservation per node and commodity';

defcost.. z =e= sum((arc(i,j),k), cost(i,j,k)*f(i,j,k));

capacity(arc(i,j)).. sum(k, f(i,j,k)) =l= cap(i,j);

balance(n,k).. sum(arc(n,j), f(n,j,k)) - sum(arc(i,n), f(i,n,k)) =e= -dem(n,k);

Model mcf / all /;

solve mcf using lp minimizing z;

display f.l, z.l;
