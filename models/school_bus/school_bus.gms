$title School Bus Assignment (open-optimization-or-book, ch. 2)

$onText
Assign each of five buses to exactly one of five schools, and each school
to exactly one bus, at minimum total fuel cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        school_bus_gurobi.ipynb, school_bus_pulp.ipynb
$offText

Set
   b 'bus'    / 1*5 /
   s 'school' / A*E /;

Table cost(b,s) 'fuel cost of bus b serving school s'
        A    B    C    D    E
   1   50   80   60   90  100
   2   60   85   55   70  110
   3   75   65   50   85   90
   4   70   90   55   80   95
   5   80   70   60   75   85;

Binary Variable x(b,s) 'bus b serves school s';
Free Variable z 'total fuel cost';

Equation
   defcost     'total fuel cost'
   oneSchool(b) 'each bus serves one school'
   oneBus(s)    'each school is served by one bus';

defcost.. z =e= sum((b,s), cost(b,s)*x(b,s));

oneSchool(b).. sum(s, x(b,s)) =e= 1;

oneBus(s).. sum(b, x(b,s)) =e= 1;

Model bus / all /;

solve bus using mip minimizing z;

display x.l, z.l;
