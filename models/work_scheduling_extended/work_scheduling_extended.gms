$title LP Burger with Part-Time Workers (open-optimization-or-book, ch. 2)

$onText
Extends work_scheduling: besides full-time employees (five consecutive
days) there may be at most two part-time workers (two consecutive days).
As in the book, the objective is the total number of worker-days, so each
shift type is weighted with its length.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        work_scheduling_extended_gurobi.ipynb, work_scheduling_extended_pulp.ipynb
$offText

Set
   d 'day'        / Mon, Tue, Wed, Thu, Fri, Sat, Sun /
   k 'shift type' / full, part /;
Alias (d,dd);

Parameter
   req(d)    'employees required' / Mon 6, Tue 4, Wed 5, Thu 4, Fri 3, Sat 7, Sun 7 /
   len(k)    'shift length (days)' / full 5, part 2 /
   maxcnt(k) 'maximum number of workers' / part 2 /;

* works(k,d,dd): a worker of type k starting on day dd works on day d.
* The mod() makes the week circular.
Set works(k,d,dd) 'type-k worker starting on dd works on d';
works(k,d,dd) = mod(ord(d) - ord(dd) + card(d), card(d)) < len(k);

Integer Variable x(k,d) 'workers of type k starting on day d';
Free Variable z 'total worker-days';

Equation
   defdays  'total worker-days'
   staff(d) 'staffing requirement'
   limit(k) 'limit on the number of workers of a type';

defdays.. z =e= sum((k,d), len(k)*x(k,d));

staff(d).. sum(works(k,d,dd), x(k,dd)) =g= req(d);

* Only defined for shift types with a limit (maxcnt(k) > 0).
limit(k)$maxcnt(k).. sum(d, x(k,d)) =l= maxcnt(k);

Model burger / all /;

solve burger using mip minimizing z;

display x.l, z.l;
