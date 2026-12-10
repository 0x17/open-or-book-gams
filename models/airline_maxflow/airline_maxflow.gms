$title Airline Transfer Network, Maximum Flow (open-optimization-or-book, ch. 2)

$onText
Send as many passengers as possible from s to t through a network of
flights with limited seats. Every airport except s and t passes on all
passengers it receives.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        airline_maxflow_gurobi.ipynb, airline_maxflow_pulp.ipynb
$offText

Set
   n 'airport' / s, a, b, c, d, e, t /
   src(n) 'source' / s /
   snk(n) 'sink'   / t /;
Alias (n,i,j);

Set arc(i,j) 'flight' / s.(a,b,c), a.(c,d), b.(c,e), c.(d,e,t), d.e, e.t /;

Parameter cap(i,j) 'seats on the flight'
   / s.a 4, s.b 2, s.c 8, a.c 5, a.d 2, b.c 6, b.e 9, c.d 1, c.e 3, c.t 4, d.e 7, e.t 5 /;

Positive Variable x(i,j) 'passengers on the flight';
Free Variable z 'passengers leaving the source';

x.up(arc) = cap(arc);

Equation
   defflow    'flow out of the source'
   balance(n) 'flow conservation at transfer airports';

defflow.. z =e= sum(arc(i,j)$src(i), x(i,j));

balance(n)$(not src(n) and not snk(n))..
   sum(arc(n,j), x(n,j)) =e= sum(arc(i,n), x(i,n));

Model maxflow / all /;

solve maxflow using lp maximizing z;

display x.l, z.l;
