$title Traveling Salesman with Subtour Cuts (open-optimization-or-book)

$onText
Find the shortest round trip through n random cities. The model only
requires every city to have two tour edges; solutions can then consist of
several separate cycles (subtours). After each solve, every subtour S gets
the cut "at most |S|-1 edges inside S", and the model is solved again,
until the solution is a single tour. This replaces the Gurobi lazy
constraint callback of the notebook with a solve loop.

Cities: first n cities of the notebook's instance, from cities_<n>.csv
(written by tools/tsp_cities.py). Run with --n=415 for the book's instance.

Source: https://github.com/open-optimization/open-optimization-or-book
        instructive-code/TSP-Compare Algorithms.ipynb
$offText

$if not set n $set n 15

Set
   i  'city'
   xy 'coordinate' / x, y /;
Alias (i,j);

Table pos(i<,xy) 'city coordinates'
$onDelim
$include "%system.fp%cities_%n%.csv"
$offDelim
;

* Each undirected edge is stored once, as (i,j) with j before i.
Set e(i,j) 'edge';
e(i,j) = ord(j) < ord(i);

Parameter c(i,j) 'edge length';
c(e(i,j)) = sqrt(sum(xy, sqr(pos(i,xy) - pos(j,xy))));

Set
   cc        'possible cuts' / cut1*cut5000 /
   cut(cc)   'cuts added so far'
   inS(cc,i) 'cities in the subtour of cut cc';
* Start without cuts (GAMS requires the sets to be assigned before the solve).
cut(cc) = no;
inS(cc,i) = no;

Binary Variable x(i,j) 'edge is in the tour';
Free Variable z 'tour length';

Equation
   deflength  'tour length'
   degree(i)  'two tour edges at every city'
   subtour(cc) 'at most |S|-1 edges inside subtour S';

deflength.. z =e= sum(e, c(e)*x(e));

degree(i).. sum(e(i,j), x(i,j)) + sum(e(j,i), x(j,i)) =e= 2;

subtour(cut).. sum(e(i,j)$(inS(cut,i) and inS(cut,j)), x(i,j)) =l= sum(i$inS(cut,i), 1) - 1;

Model tsp / all /;

Set
   open(i)  'cities not yet in a found cycle'
   comp(i)  'cities in the current cycle'
   front(i) 'cities reached in the last step';
Scalar
   ncut  'number of cuts' / 0 /
   nsub  'subtours found in the last solution';

repeat
   solve tsp using mip minimizing z;
   abort$(tsp.modelStat <> %modelStat.optimal% and tsp.modelStat <> %modelStat.integerSolution%) 'solve failed';

*  Split the chosen edges into cycles: start at the first open city and add
*  neighbours until no new city is reached.
   nsub = 0;
   open(i) = yes;
   while(card(open),
      comp(i) = no;
      loop(i$(open(i) and card(comp) = 0), comp(i) = yes);
      front(i) = comp(i);
      while(card(front),
         front(j) = not comp(j) and sum(front(i), round(x.l(i,j)$e(i,j) + x.l(j,i)$e(j,i)));
         comp(front) = yes;
      );
      open(comp) = no;
      if(card(comp) < card(i),
         nsub = nsub + 1;
         ncut = ncut + 1;
         abort$(ncut > card(cc)) 'too many cuts, enlarge set cc';
         cut(cc)$(ord(cc) = ncut) = yes;
         inS(cc,comp)$(ord(cc) = ncut) = yes;
      );
   );
   display nsub;
until nsub = 0;

display ncut, z.l;
