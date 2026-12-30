# Working notes

> These are the raw notes and programs behind the theorem, written by Claude agents under the direction of Olivier Cedrati on 28 December 2026. The reports are in French and have been read by AI only. Errors and negative results are kept. The published statements are in [THEOREM.md](../THEOREM.md).

| Folder | Content |
| --- | --- |
| [`1-slope-and-core/`](1-slope-and-core/) | The search up to 30,000 (`sol.c`, `run.py`), the extraction of the hearts (`core.py`), the table of the flanks (`table.py`), the test of the rule with multiples of <i>p</i> (`rule.py`) and the exact certificates (`cert.py`) |
| [`2-heart/`](2-heart/REPORT.md) | The theorem: proof, counts, other hearts, and a list of every statement with its status |
| [`3-lambda/`](3-lambda/NOTE.md) | The criterion with <i>JJ̄</i> and the explicit matrix |
| [`4-bibliography/`](4-bibliography/REPORT.md) | The literature search |
| [`5-last-sixty/`](5-last-sixty/results.txt) | The 60 classes below 3,000 that a first, short search had left without an infinite family. A longer search finds one for 56 of them, and a still longer one (`last_four.txt`) for the last 4 |
| [`7-every-class/`](7-every-class/results.txt) | All 767 classes below 3,000, tested at the denominators <i>s</i> <i>q</i> and 2<i>s</i> <i>q</i>: an intertwined point is found for each one (`search_s_times_step.c`), and checked by another program (`verify_all.py`) |
| [`6-the-136/`](6-the-136/) | The 136 cases below 30,000 that had no explanation: they come from four hearts (`prep.py` finds them, `cov.py` and `cov9.py` generate every case back) |
| [`8-lean-tables/`](8-lean-tables/) | The programs that write the data for Lean: `scan.py` and `scan2.py` find the two parabolics of each coincidence, `emit.py` and `mkfinal.py` write the tables, `gen.py` and `mk.py` write `NewHearts.lean` |
| [`9-germination/`](9-germination/) | The test of the explicit point <i>h</i>·0 on 1,508 coincidences modulo two large primes (`test_formula.py`), and an independent check with exact polynomials (`exact_check.py`), before and after the Lean proof. `check_germ.py` runs alone: it finds the 220 coincidences below 120 again, with exact polynomials, and checks the three equalities of the proof for each one; they fail for 300 pairs that are not coincidences |
| [`10-first-seeds/`](10-first-seeds/README.md) | Which classes give the first coincidences, for <i>a</i> − <i>b</i> from 1 to 34: the programs, the predictions, and a [plain table](10-first-seeds/classes.tsv) of the 1,309 classes with the reason for each exclusion |
| [`11-parallel-agents/`](11-parallel-agents/README.md) | The agents on the two open classes: the integer *d*<sub>2</sub>(*c*) that a coincidence forces to vanish, its formulas (cocycle, Dedekind–Apostol and Bernoulli sums, lens spaces), the mirror and parabolic symmetries, the bridge with quantum rationals, the parity theorem, the far search up to *n* = 10<sup>11</sup>, the pumps, and the negative results |
| [`12-note/`](12-note/NOTE.md) | A draft note for a first human review (in French): the two theorems, the census, the open question of the twins, what is proved (Lean, written proof, computed), what fails, the conjectures, and the questions for a reviewer |

The steps before the theorem are in [jones-rational-coincidences](https://github.com/cedrati/jones-rational-coincidences/tree/main/research): the golden family, the families F1 to F5, and the census below 3,000.

**The programs** are kept as they were used, with their data. All paths are relative to this folder: each program finds its files from its own place, so it can be run from anywhere. Shared modules are in [`0-shared/`](0-shared/), data files in the `data/` folder of each step.

To run them: Python 3.9 or later with `sympy` and `numpy` (and `cypari` for the ideals of step 10); the C files are compiled with `gcc -O3 -o NAME NAME.c` in their folder. Some programs take minutes or hours; the results they printed are kept next to them.

## Mistakes made on the way

- The congruence of §7 was first announced as a property of torus remainders. It holds for **every** coincidence.
- The golden family was first attached to the step 0. It is the step −1.
- A series with denominators 2101, 2401, 2501 was taken for a new family. It was F4 with <i>n</i> = 9, already proved.
- The search below 30,000 only kept the cases with <i>s</i> ≡ ±1 modulo <i>p</i>. This filter hid 136 coincidences, found by the last audit: there are 741, not 605. They were explained later.
- The rule on the flanks was first thought to depend only on the numerators. The denominators matter.
