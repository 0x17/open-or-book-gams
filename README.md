# GAMS and GAMSPy models for the Open Optimization OR book

This repository translates the optimization models of Robert Hildebrand's
open textbook *Mathematical Programming and Operations Research*
([open-optimization-or-book](https://github.com/open-optimization/open-optimization-or-book))
into [GAMS](https://www.gams.com) and [GAMSPy](https://gamspy.readthedocs.io).
The book itself uses Python (PuLP, gurobipy) and Excel.

Every model comes twice: as a GAMS file (`.gms`) and as a GAMSPy script
(`.py`). Both are written in indexed form (sets, parameters, indexed
equations), even where the book's notebooks write out each variable, and are
tested against the objective values of the original notebooks.

## Models

| Model | Book example | Type | Original notebooks |
|---|---|---|---|
| [absolute_value](models/absolute_value) | [Example 4.7: Minimizing an Absolute Value](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-125001r7) | LP | [`absolute_value_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/absolute_value_gurobi.ipynb), [`absolute_value_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/absolute_value_pulp.ipynb) |
| [airline_maxflow](models/airline_maxflow) | [Example 4.12: Airline Transfer Network: Maximizing Passenger Throughput](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-133001r12) | LP | [`airline_maxflow_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/airline_maxflow_gurobi.ipynb), [`airline_maxflow_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/airline_maxflow_pulp.ipynb) |
| [assignment_problem](models/assignment_problem) | [Example 2.15: Hiring for tasks](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-82001r15)<br>[Example 4.6: Hiring for tasks](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-115027r6) | MIP | [`assignment_problem_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/assignment_problem_gurobi.ipynb), [`assignment_problem_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/assignment_problem_pulp.ipynb) |
| [bakery_production](models/bakery_production) | [Example 2.6: Bakery Production](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-72016r6) | MIP | [`bakery_production_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/bakery_production_gurobi.ipynb), [`bakery_production_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/bakery_production_pulp.ipynb) |
| [diet_problem](models/diet_problem) | [Example 2.8: The Diet Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-73010r8) | MIP | [`diet_problem_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/diet_problem_gurobi.ipynb), [`diet_problem_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/diet_problem_pulp.ipynb) |
| [diet_problem_next](models/diet_problem_next) | [Example 2.9: The Next Diet Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-73013r9) | LP | [`diet_problem_next_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/diet_problem_next_gurobi.ipynb), [`diet_problem_next_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/diet_problem_next_pulp.ipynb) |
| [knapsack](models/knapsack) | [Example 15.1: Knapsack](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch15.xhtml#x25-399004r1) | MIP | [`knapsack_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack_gurobi.ipynb), [`knapsack_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack_pulp.ipynb) |
| [knapsack_capital_allocation](models/knapsack_capital_allocation) | [Example 2.13: Capital Allocation Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-80001r13) | MIP | [`knapsack-capital-allocation-gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack-capital-allocation-gurobi.ipynb), [`knapsack-capital-allocation-pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack-capital-allocation-pulp.ipynb) |
| [knapsack_three_two_one](models/knapsack_three_two_one) | [Example 2.12: Camping Trip](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-79001r12) | MIP | [`knapsack-three-two-one-gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack-three-two-one-gurobi.ipynb), [`knapsack-three-two-one-pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/knapsack-three-two-one-pulp.ipynb) |
| [machine_assignment](models/machine_assignment) | [Example 4.4: Machine Assignment](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-115011r4) | MIP | [`machine_assignment_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/machine_assignment_gurobi.ipynb), [`machine_assignment_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/machine_assignment_pulp.ipynb) |
| [min_coins](models/min_coins) | [Example 15.2: Min Coins](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch15.xhtml#x25-399015r2) | MIP | [`min_coins_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/min_coins_gurobi.ipynb), [`min_coins_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/min_coins_pulp.ipynb) |
| [multicommodity_flow](models/multicommodity_flow) | [Example 4.14: Multi-commodity network flow](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-134001r14) | LP | [`multicommodity_flow_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multicommodity_flow_gurobi.ipynb), [`multicommodity_flow_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multicommodity_flow_pulp.ipynb) |
| [multicommodity_sourcesink](models/multicommodity_sourcesink) | [Example 4.15: Source–Sink Multicommodity Flow](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-138001r15) | LP | [`multicommodity_sourcesink_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multicommodity_sourcesink_gurobi.ipynb), [`multicommodity_sourcesink_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multicommodity_sourcesink_pulp.ipynb) |
| [multi_period_investment](models/multi_period_investment) | [Example 4.16: Multi-Period Capital Investment Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-142001r16) | MIP | [`multi_period_investment_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multi_period_investment_gurobi.ipynb), [`multi_period_investment_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/multi_period_investment_pulp.ipynb) |
| [network_flow](models/network_flow) | [Example 4.10: Minimum-Cost Network Flow](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-130001r10) | LP | [`network_flow_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/network_flow_gurobi.ipynb), [`network_flow_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/network_flow_pulp.ipynb) |
| [production_10period](models/production_10period) | [Example 4.2: Production Planning with 10 Periods (T = 10)](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-113009r2) | LP | [`production_10period_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_10period_gurobi.ipynb), [`production_10period_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_10period_pulp.ipynb) |
| [production_overtime](models/production_overtime) | [Example 4.3: Production Planning with Overtime (T = 10)](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-114007r3) | LP | [`production_overtime_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_overtime_gurobi.ipynb), [`production_overtime_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_overtime_pulp.ipynb) |
| [production_planning](models/production_planning) | [Example 2.4: Production Planning](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-72004r4) | LP | [`production_planning_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_planning_gurobi.ipynb), [`production_planning_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/production_planning_pulp.ipynb) |
| [school_bus](models/school_bus) | [Example 4.5: School Bus Routing Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch4.xhtml#x12-115018r5) | MIP | [`school_bus_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/school_bus_gurobi.ipynb), [`school_bus_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/school_bus_pulp.ipynb) |
| [tsp](models/tsp) | Book 2: Traveling Salesman Problem (not in the HTML preview) | MIP, solve loop | [`TSP-Compare Algorithms.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/instructive-code/TSP-Compare%20Algorithms.ipynb) |
| [work_scheduling](models/work_scheduling) | [Example 2.10: Work Scheduling Problem](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-78001r10) | MIP | [`work_scheduling_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/work_scheduling_gurobi.ipynb), [`work_scheduling_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/work_scheduling_pulp.ipynb) |
| [work_scheduling_extended](models/work_scheduling_extended) | [Example 2.11: LP Burger - extended](https://open-optimization.github.io/open-optimization-or-book/html/book1-epubch2.xhtml#x10-78018r11) | MIP | [`work_scheduling_extended_gurobi.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/work_scheduling_extended_gurobi.ipynb), [`work_scheduling_extended_pulp.ipynb`](https://github.com/open-optimization/open-optimization-or-book/blob/master/Intro-Math-Programming/baseText/optimization/optimization-examples/work_scheduling_extended_pulp.ipynb) |

Original notebooks are in
[`optimization-examples/`](https://github.com/open-optimization/open-optimization-or-book/tree/master/Intro-Math-Programming/baseText/optimization/optimization-examples)
of the book repository, the TSP notebook in `instructive-code/`.

The "Book example" links point into the book's
[HTML preview](https://open-optimization.github.io/open-optimization-or-book/html/).
Its anchors are generated when the book is built and can change; refresh them
with `python tools/book_links.py <path to book checkout>`.

The TSP replaces the notebook's Gurobi lazy-constraint callback with a loop
that solves, adds a cut for every subtour and solves again. It uses the first
n cities of the notebook's random instance (`models/tsp/cities_<n>.csv`,
written by `tools/tsp_cities.py`); the default is 15 cities, the book's
instance has 415 (`gams tsp.gms --n=415`, `main(415)`). The notebook's
simulated-annealing comparison is not translated. `TSP-Assymetric.ipynb` is
not translated either: despite its name it builds a symmetric model, and its
"IP only" part requires degree 1 instead of 2.

## Running

```
pip install -r requirements.txt
python models/diet_problem/diet_problem.py   # GAMSPy
gams models/diet_problem/diet_problem.gms    # GAMS
```

`pip install gamspy` includes a GAMS system with a size-limited demo license,
which is enough for these models except the 415-city TSP.

## Tests

```
pytest
```

For every model the tests solve the `.gms` and the `.py` file, check that the
solve was successful, compare both objectives with the reference value in
`tests/reference.json`, and check that the two agree. The `.gms` files run
with the GAMS system in `$GAMS_SYSDIR` if set, otherwise with the one bundled
with GAMSPy. The 415-city TSP is only tested with `TSP_FULL=1`, since it is
slow and too big for the demo license used in CI.

Reference values come from `tools/extract_reference.py --rerun <path to book
checkout>`. It takes the objective from the solver output saved in the
original notebooks (`"how": "extracted"`); for notebooks saved without
output it runs the PuLP version once (`"how": "rerun"`, needs
`pip install -r tools/requirements.txt`). Entries with `"how": "manual"` were
added by hand. The 15-city TSP reference (`"how": "held-karp"`) is computed
exactly by `tools/tsp_cities.py 15 --held-karp`. Model names use underscores where the upstream files use
hyphens.

## License

MIT, see [LICENSE](LICENSE). The original code is © Robert Hildebrand, also
under MIT; see [NOTICE.md](NOTICE.md).
