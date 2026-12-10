$title Multi-Period Capital Investment (open-optimization-or-book, ch. 2)

$onText
Start with $50,000 and choose investments over four periods. An investment
made in a period pays out at the start of the next period, and only those
payouts can be spent then. Maximize the payout of the period-4
investments. As in the book's model, money not spent in a period is not
carried forward.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        multi_period_investment_gurobi.ipynb, multi_period_investment_pulp.ipynb
$offText

Set
   t 'period'     / 1*4 /
   j 'investment' / A*L /
   jt(j,t) 'investment j is available in period t'
           / (A,B,C).1, (D,E,F).2, (G,H,I).3, (J,K,L).4 /;

Parameter
   cost(j) 'investment required ($)'
           / A 10000, B 20000, C 15000, D 12000, E 25000, F 18000
             G 15000, H 10000, I 20000, J  8000, K 16000, L 12000 /
   pay(j)  'payout in the next period ($)'
           / A 15000, B 30000, C 22000, D 18000, E 35000, F 26000
             G 20000, H 14000, I 28000, J 10000, K 22000, L 16000 /;

Scalar start 'starting capital ($)' / 50000 /;

Binary Variable x(j) 'make investment j';
Free Variable z 'cash at the end of period 4 ($)';

Equation
   defcash   'payout of the last-period investments'
   budget(t) 'spending is covered by the cash available';

defcash.. z =e= sum(jt(j,t)$(ord(t) = card(t)), pay(j)*x(j));

* jt(j,t-1) selects the investments of the previous period; it is empty for
* t = 1, where the starting capital is available instead.
budget(t).. sum(jt(j,t), cost(j)*x(j)) =l= start$(ord(t) = 1) + sum(jt(j,t-1), pay(j)*x(j));

Model invest / all /;

solve invest using mip maximizing z;

display x.l, z.l;
