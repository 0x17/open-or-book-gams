$title LP Burger Work Scheduling (open-optimization-or-book, ch. 2)

$onText
Every employee works five consecutive days, and the week wraps around
(starting on Saturday means working Saturday to Wednesday). Find the
minimum number of employees, by start day, that meets each day's staffing
requirement.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        work_scheduling_gurobi.ipynb, work_scheduling_pulp.ipynb
$offText

Set d 'day' / Mon, Tue, Wed, Thu, Fri, Sat, Sun /;
Alias (d,dd);

Parameter req(d) 'employees required' / Mon 6, Tue 4, Wed 5, Thu 4, Fri 3, Sat 7, Sun 7 /;

Scalar len 'shift length (days)' / 5 /;

* works(d,dd): an employee starting on day dd works on day d. The mod()
* makes the week circular.
Set works(d,dd) 'employee starting on dd works on d';
works(d,dd) = mod(ord(d) - ord(dd) + card(d), card(d)) < len;

Integer Variable x(d) 'employees starting on day d';
Free Variable z 'total number of employees';

Equation
   defcount 'total number of employees'
   staff(d) 'staffing requirement';

defcount.. z =e= sum(d, x(d));

staff(d).. sum(works(d,dd), x(dd)) =g= req(d);

Model burger / all /;

solve burger using mip minimizing z;

display x.l, z.l;
