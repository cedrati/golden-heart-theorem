# Six agents on the two open classes (29 December 2026)

Six Claude agents worked in parallel on the two open classes of *a* − *b* = 28, the words (1, 9, 11, 2, 2) and (1, 2, 2, 11, 9). Each folder holds the agent's report (`REPORT.md`, in French), its programs and its small outputs, kept as they were used: the paths in the programs point to the agents' working folders, so they are not runnable as they are. Nothing here is in Lean.

| Folder | Question | Result |
| --- | --- | --- |
| [`C/`](C/REPORT.md) | How the cross determinant *D*<sub>*c*</sub>(*u*) = det(*M v*<sub>*c*</sub>, *v*<sub>*c′*</sub>) depends on *c* | For every admissible *c*, *D*<sub>*c*</sub> vanishes to order at least 2 at *u* = 1 (a proof in the report: the first-order deformation of ρ is a coboundary). The next coefficient is an integer *d*<sub>2</sub>(*c*), given by an Eisenstein cocycle (sums of Dedekind–Rademacher type). A coincidence forces *d*<sub>2</sub>(*c*) = 0. Computed: every zero of *d*<sub>2</sub> found for the fertile classes is a coincidence (34,262 cases), one false positive among 327 sterile classes, and for the open class no zero for 43,578 admissible *c* up to denominator 1,000 (smallest \|*d*<sub>2</sub>\| = 1,680). **Proving that *d*<sub>2</sub>(*c*) ≠ 0 for every admissible *c* would prove that the open classes are sterile.** Open |
| [`A/`](A/REPORT.md) | An arithmetic obstruction in the field of degree 13 of the half | None. The order is maximal and the class group is trivial (certified, without GRH); the conditions that link *c* and *c′* live only at 2 and 7, and tests there do not separate the open classes from the fertile ones |
| [`S/`](S/REPORT.md) | The structure of the set of starting points | For the fertile classes, the starting points form the orbit of a thin group (their number grows like *X*<sup>1.0–1.5</sup>), with no simple law. A necessary condition: [*c*]<sub>*q*</sub> must equal the kernel of *M* modulo the half (the "fibre"). For (1, 9, 11, 2, 2), the only point of the fibre up to denominator 8,000 is −1137/6229, which is not a starting point (checked again exactly: *M v*<sub>*c*</sub> is divisible by *x*, and *D*<sub>*c*</sub> ≠ 0) |
| [`J/`](J/REPORT.md) | The test at the centre, deeper | The open class passes it modulo 7 up to order 4, modulo 49 up to order 3, modulo 343 at order 2, modulo 16 and 32 at order 3, with new programs (128-bit keys) checked against the old ones |
| [`D/`](D/REPORT.md) | A devil's advocate: is the framework sound? | No flaw that changes a status: the notion of starting point covers every coincidence, the census of the 1,309 classes was redone independently, the search finds 12 starting points planted far away, the 1,141 exclusions are right. Two errors of wording, now corrected in §9 of the theorem: the mirror class had been searched only up to 20,000 (now 100,000), and 7 of the 16 classes excluded by the ideals have no pointwise obstruction |
| [`L/`](L/REPORT.md) | The literature | Nothing on the precise question. Related tools: Ren–Yanagawa, Wakui, Miyamoto, the Burau annulus (Morier-Genoud–Ovsienko–Veselov; Elzenaar, Gong, Martin, Schillewaert), Jouteur's uniqueness result |

## Afterwards: the values of *d*<sub>2</sub> for the open class

`C/d2_floor.py` (output in `C/d2_floor.txt`), on the 43,578 admissible *c* with denominator up to 1,000 (**computed**):

- every value of *d*<sub>2</sub>(*c*) is a multiple of 240;
- the smallest absolute value is 1,680 = 7 · 240, and it comes back again and again (*c* = 17/15, −5/17, −73/181, −43/219, −97/397, 491/453, …); the values 240, 480, …, 1,440 never occur;
- the factor 240 is not special to the open class: over 24 other classes, fertile and sterile alike, the gcd of the values of *d*<sub>2</sub> is 3, 15, 48, 96 or 240 depending on the class (`C/d2_gcd_classes.py`); so it says nothing about a link with the Eisenstein series *E*<sub>4</sub> or the lattice *E*<sub>8</sub>;
- *d*<sub>2</sub>/240 is congruent to 0, 1 or −1 modulo 7, never to ±2 or ±3; this does not exclude 0;
- so a bound of the form \|*d*<sub>2</sub>(*c*)\| ≥ *C* · *N*, proposed by ChatGPT, is false: \|*d*<sub>2</sub>\|/*N* goes down to 1.7 for *N* < 1,000 and has no positive lower bound.

The natural conjecture is rather \|*d*<sub>2</sub>(*c*)\| ≥ 1,680 for every admissible *c* of the open classes, which would prove that they are sterile. The fractions where the value 1,680 is reached look like a family, which would be the place to start.

A first step in that direction (`C/d2_orbits.py`, output in `C/d2_orbits.txt`, **computed**, not proved):

- \|*d*<sub>2</sub>\| does not change when *c* is replaced by *E* · *c*, with *E* = *hW* = (−575, −232, −518, −209): for 3,000 random admissible *c*, *E* · *c* is again admissible and *d*<sub>2</sub>(*E* · *c*) = ±*d*<sub>2</sub>(*c*) every time (same sign 1,650 times, opposite sign 1,350 times);
- so the value 1,680 does come back along each orbit of *E*: 17/15 and −73/181 are in the same orbit, and so are −5/17 and 1,069/963;
- but this does not explain everything: the 11 points with \|*d*<sub>2</sub>\| = 1,680 and *N* ≤ 1,000 fall into 9 different orbits. Another symmetry, or a real family, is still to be found.

The question therefore becomes: on the orbits of *E*, does \|*d*<sub>2</sub>\| stay at least 1,680? A proof that \|*d*<sub>2</sub>\| is invariant under *E* would be the first lemma.

Two more checks (`C/d2_congruences.py`, output in `C/d2_congruences.txt`, **computed**):

- **No other symmetry of the class** (short written proof in the program). The matrices *g* with *g*<sup>−1</sup>*hg̃* = *h* are those that commute with *E*, that is *pI* + *qB* with *B* = (*E* − *E*<sub>22</sub>*I*)/2 primitive. If *F*<sup>*k*</sup> = ±*E*, the *B*-coordinate of *F*<sup>*k*</sup> is *q* times an integer and equals 2, so *q* divides 2; *q* = ±1 has no solution. So *E* is not a power of a smaller matrix, and these symmetries are only ±*E*<sup>*k*</sup>. They cannot join the 9 orbits found above.
- **No congruence among those tried proves *d*<sub>2</sub> ≠ 0.** Modulo 7, *d*<sub>2</sub>/240 is 0, 1 or −1. For every other modulus tried (23 moduli between 2 and 1,680, including 49, 343, 840 and 1,680), the residue 0 does occur. This does not exclude every congruence (remark by ChatGPT), but it suggests that the floor at 1,680 is a matter of size, not of arithmetic.
- The sign of *d*<sub>2</sub> does not follow the position of *c* relative to the two fixed points of *E*.
- **The sign under *E* is explained by the normalisation** (`C/d2_sign_rule.py`, 1,500 out of 1,500, **computed**). The pair (*c*, *c*′) moves to (*E* · *c*, *E* · *c*′), because *E* commutes with (*E* − *I*)/*m* (remark by ChatGPT). On vectors without normalisation, the data say *d*<sub>2</sub>(*Ex*) = det(*E*) · *d*<sub>2</sub>(*x*) = −*d*<sub>2</sub>(*x*), and *d*<sub>2</sub>(−*x*) = −*d*<sub>2</sub>(*x*). The sign seen before only depends on whether *E* · *x* had to be turned around to get a positive denominator. Proving this identity from the cocycle formula is the first lemma to prove.
- **The reason: *E* acts on the whole polynomial as the mirror *u* ↦ 1/*u*** (**computed**, `C/D_mirror.py` and `C/D_mirror_classes.py`). For 124 admissible *c* of the open class, the polynomial *D*<sub>*E*·*c*</sub>(*u*) has exactly the coefficients of *D*<sub>*c*</sub>(*u*) in reverse order, up to sign: *D*<sub>*E*·*c*</sub>(*u*) = ±*u*<sup>*k*</sup>*D*<sub>*c*</sub>(1/*u*). The same holds, with no exception, in 3 fertile classes, 3 sterile classes and the mirror twin (15 values of *c* each); only the sign varies. This is natural, since *E* = *hW* contains the swap *W*, which acts as the mirror *u* ↔ 1/*u*. The invariance of \|*d*<sub>2</sub>\| follows at once, because the double zero at *u* = 1 is sent to itself. Now **proved in Lean** for every class (`lean/Mirror.lean`, theorem `mirror_D`): with *E* · *c* written as the fraction of the word *h g̃ S*, det(*M v*<sub>*hg̃S*</sub>, *v*<sub>*hg̃′S*</sub>)(*u*) = −det(*M v*<sub>*g*</sub>, *v*<sub>*g′*</sub>)(1/*u*). The sign and the power of *u* seen above come from the choice of words.

Checked again by the main session: the double zero of *D*<sub>*c*</sub> at *u* = 1 for 12 random admissible *c* of the open class, and the fibre point −1137/6229.
