$title Minimum Number of Coins (open-optimization-or-book, ch. 11)

$onText
Pay exactly 83 cents with as few pennies, nickels, dimes and quarters as
possible.

Source: https://github.com/open-optimization/open-optimization-or-book
        Intro-Math-Programming/baseText/optimization/optimization-examples/
        min_coins_gurobi.ipynb, min_coins_pulp.ipynb
$offText

Set k 'coin' / penny, nickel, dime, quarter /;

Parameter val(k) 'value (cents)' / penny 1, nickel 5, dime 10, quarter 25 /;

Scalar amount 'amount to pay (cents)' / 83 /;

Integer Variable x(k) 'number of coins used';
Free Variable z 'total number of coins';

Equation
   defcount 'total number of coins'
   pay      'pay the exact amount';

defcount.. z =e= sum(k, x(k));

pay.. sum(k, val(k)*x(k)) =e= amount;

Model coins / all /;

solve coins using mip minimizing z;

display x.l, z.l;
