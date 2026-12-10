$title Assignment Problem: Hiring for Tasks (open-optimization-or-book, ch. 2)

$onText
Assign each of three people to exactly one of three tasks, and each task
to exactly one person, at minimum total cost.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        assignment_problem_gurobi.ipynb, assignment_problem_pulp.ipynb
$offText

Set
   p 'person' / 1*3 /
   t 'task'   / 1*3 /;

Table cost(p,t) 'cost of person p doing task t ($)'
       1   2   3
   1  45  38  60
   2  52  41  33
   3  27  49  56;

Binary Variable x(p,t) 'person p does task t';
Free Variable z 'total cost ($)';

Equation
   defcost     'total cost'
   oneTask(p)  'each person gets one task'
   onePerson(t) 'each task gets one person';

defcost.. z =e= sum((p,t), cost(p,t)*x(p,t));

oneTask(p).. sum(t, x(p,t)) =e= 1;

onePerson(t).. sum(p, x(p,t)) =e= 1;

Model assign / all /;

solve assign using mip minimizing z;

display x.l, z.l;
