$title Machine Assignment (open-optimization-or-book, ch. 2)

$onText
Assign one job to each of four machines, and one machine to each job, at
minimum total cost. The notebooks number machines and jobs from 0; here
they are m1-m4 and j1-j4.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        machine_assignment_gurobi.ipynb, machine_assignment_pulp.ipynb
$offText

Set
   i 'machine' / m1*m4 /
   j 'job'     / j1*j4 /;

Table cost(i,j) 'cost of machine i doing job j'
        j1  j2  j3  j4
   m1    9   2   7   8
   m2    6   4   3   7
   m3    5   8   1   8
   m4    7   6   9   4;

Binary Variable x(i,j) 'machine i does job j';
Free Variable z 'total cost';

Equation
   defcost      'total cost'
   oneMachine(j) 'each job gets one machine'
   oneJob(i)     'each machine gets one job';

defcost.. z =e= sum((i,j), cost(i,j)*x(i,j));

oneMachine(j).. sum(i, x(i,j)) =e= 1;

oneJob(i).. sum(j, x(i,j)) =e= 1;

Model assign / all /;

solve assign using mip minimizing z;

display x.l, z.l;
