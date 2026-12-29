# Where do the first seeds come from?

The statements are in [§9 of the theorem page](../../THEOREM.md). Everything here is computed, except the necessary conditions, which are proved in Lean ([`Seeds.lean`](../../lean/Seeds.lean), [`Sterile.lean`](../../lean/Sterile.lean)).

**The data, in plain text: [`classes.tsv`](classes.tsv)** and **[`coincidences.tsv`](coincidences.tsv)** (one coincidence for each class that gives some, checked with exact Laurent polynomials by `certify_exact.py`). One line for each of the 1,309 classes with *a* − *b* from 1 to 34: the class, whether coincidences were found, and the reason when it is excluded.

| | *a* − *b* from 1 to 26 | from 27 to 34 |
| --- | --- | --- |
| Coincidences found | 102 | 64 |
| Passes both conditions, nothing found yet (starting points up to 20,000) | 0 | 2 |
| Excluded, because det *M* is negative at a point of the unit circle | 540 | 555 |
| Excluded, because det *M* vanishes at a point of a finite field where *M* does not | 16 | 14 |
| Excluded by the comparison of ideals only | 7 | 9 |

For a class that is excluded, the necessary condition is a Lean theorem; the evaluation at the point, or the comparison of ideals, is done by the programs, not by Lean. For the 22 classes whose reason is given at a root *q* = *u*², the same argument is used on *u*²: the entries of *M*, up to a factor *u*, and the half *x* only involve even powers of *u*. No class that gives coincidences has a certificate of exclusion.

| Program | What it does |
| --- | --- |
| `adn.py`, `ext.py` | lists the classes, tests the first condition, searches for coincidences |
| `s.c`, `ex.py`, `verif.py`, `deep.py` | longer searches |
| `halves.py`, `ideal.py`, `ideal2.py`, `gcdtest.py` | the halves *x* and the second condition (needs `cypari`) |
| `predict.py` | wrote `predictions_27_34.pkl` before the search |
| `cert.py`, `cert2.py`, `cert4.py`, `table.py` | the certificates of exclusion, and `classes.tsv` |
| `obs.py` | a test at roots of unity, which excludes nothing |
| `ff.py`, `ff2.py`, `ff3.py` | an exact test in finite fields 𝔽<sub>l</sub>, *l* ≤ 71: all pairs (*v<sub>c</sub>*, *v<sub>Rc</sub>*) modulo *l*, with *R* = (*E* − 1)/(*a* − *b*), as orbits of a finite-index group. It excludes neither the two open classes nor the classes that only the ideals exclude; for large *l* every pair is reached, so such a test sees nothing |
| `pic.py`, `real.py`, `realneg.py`, `realneg2.py` | three more tests on the two open classes, which separate nothing: the class group of the field of the half *x* (trivial for every class that passes both conditions whose half is irreducible: `data/class_groups.txt`); the real positive values of *u*² (the half has no such root, its coefficients are positive); the real negative values, where the starting point *c* is forced by the kernel of *M* (it locates the starting point, but the two open classes look like the 12 classes that give coincidences with a far starting point) |
| `certify_exact.py` | builds one coincidence for each class from the starting points found, and checks it exactly; writes `coincidences.tsv` |

The programs are kept as they were used, and their data are in [`data/`](data/). Compile the search first: `gcc -O3 -o s s.c`. Then, for example, `python3 table.py` rebuilds `classes.tsv`, and `python3 certify_exact.py` rebuilds `coincidences.tsv` (a few minutes).
