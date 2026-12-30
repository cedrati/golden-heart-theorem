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
- **The reason: *E* acts on the whole polynomial as the mirror *u* ↦ 1/*u*** (**computed**, `C/D_mirror.py` and `C/D_mirror_classes.py`). For 124 admissible *c* of the open class, the polynomial *D*<sub>*E*·*c*</sub>(*u*) has exactly the coefficients of *D*<sub>*c*</sub>(*u*) in reverse order, up to sign: *D*<sub>*E*·*c*</sub>(*u*) = ±*u*<sup>*k*</sup>*D*<sub>*c*</sub>(1/*u*). The same holds, with no exception, in 3 fertile classes, 3 sterile classes and the mirror twin (15 values of *c* each); only the sign varies. This is natural, since *E* = *hW* contains the swap *W*, which acts as the mirror *u* ↔ 1/*u*. The invariance of \|*d*<sub>2</sub>\| follows at once, because the double zero at *u* = 1 is sent to itself. Now **proved in Lean** for every class (`lean/Mirror.lean`, theorem `mirror_D`): with *E* · *c* written as the fraction of the word *h g̃ S*, det(*M v*<sub>*hg̃S*</sub>, *v*<sub>*hg̃′S*</sub>)(*u*) = −det(*M v*<sub>*g*</sub>, *v*<sub>*g′*</sub>)(1/*u*). The sign and the power of *u* seen above come from the choice of words. The consequence for *d*<sub>2</sub> is also proved in Lean (`mirror_DL`, `mirror_d2`): if *D*<sub>*c*</sub> = (*u* − 1)²*Q*, then *d*<sub>2</sub>(*c*) = *Q*(1), and *D*<sub>*E*·*c*</sub> = (*u* − 1)²*Q*′ with *Q*′(1) = −*Q*(1).

Checked again by the main session: the double zero of *D*<sub>*c*</sub> at *u* = 1 for 12 random admissible *c* of the open class, and the fibre point −1137/6229.

## Two more agents: the Euclid word (W) and the orbits (O)

| Folder | Question | Result |
| --- | --- | --- |
| [`W/`](W/REPORT.md) | Write *d*<sub>2</sub> along the continued fraction, and bound it from below | **Exact formula, no bound.** From the cocycle rule alone (**written proof**, when −tr *E* = *m*², true for the twins): *d*<sub>2</sub>(*c*) = *m*[Ψ(*c*′) − Ψ(*c*)] + a quadratic term, where Ψ is a sum over the partial quotients, equal to *e*³/(3*N*) − (5/6)*eN* + 40*N*²*s*<sub>3</sub>(*e*, *N*) with the Dedekind–Apostol sum *s*<sub>3</sub> (Apostol's reciprocity is quoted, not reproved). Checked exactly on the 43,578 values of the twins and 1,694 values from 12 fertile classes (**computed**). At a soil of a fertile class, *d*<sub>2</sub> = 0 comes from a compensation between three terms of the same size; the twins show the same compensation, only not exact (at 17/15: 205 + 17,249 − 15,774 = 1,680). No term separates the two cases, and nothing reduces the question to a finite check |
| [`O/`](O/REPORT.md) | The structure of the orbits where \|*d*<sub>2</sub>\| = 1,680 | **Probably infinitely many, not linked, but a second structure.** With one canonical point per orbit of *E*: 2,167,600 orbits of height up to 10⁴, no zero, minimum 1,680, reached by 9, 10, 10, 11, 13, 17 orbits for heights 1,000 to 10,000 (**computed**). New: for an admissible *c*<sub>0</sub> and the parabolic matrix *P* that fixes it, *d*<sub>2</sub>(*P*<sup>*k*</sup>*c*) = *d*<sub>2</sub>(*c*) + *d*<sub>2</sub>(*c*<sub>0</sub>) · *kt*(*kt* + β), with *t* = det(*f*, *f*<sub>0</sub>) (**computed**, no failure; checked again by the main session on 32 cases). So a zero *c*<sub>0</sub> makes *P* an exact symmetry; this is what happens in the fertile classes, where even *D*<sub>*Pc*</sub>(*u*) = ±*D*<sub>*c*</sub>(*u*). For the twins, only ±*E*<sup>*k*</sup> |

**What this changes.** The parabolic law, if proved, gives a clear test: a coincidence would bring a new symmetry, a parabolic one, as in every fertile class. Proving this law from the cocycle formula of W is the next step. The bound \|*d*<sub>2</sub>\| ≥ 1,680 is still a **conjecture**.

**A Vieta-type descent, tested by the main session** ([`V/`](V/README.md), **computed**): the parabola of the law only exists along the powers of *P* (60/60), not along every integer shift (0/60). In fertile classes, zeros sometimes jump to smaller zeros, but not by a power of *P*, and several zeros do not descend. Negative for now: no descent proof comes out of the law as it stands.

**The parabolic law is now proved** ([`V/PARABOLIC.md`](V/PARABOLIC.md)): an exact identity for *D* (**checked by Lean**, `parabolic_D` in `lean/Mirror.lean`), then the expansion at *u* = 1 (**written proof**, using the double zero of agent C and det(*E* − *I*) = *m*²) give *d*<sub>2</sub>(*P*<sup>*k*</sup>*c*) = *d*<sub>2</sub>(*c*) + *d*<sub>2</sub>(*c*<sub>0</sub>)*k*²*t*² + *k*σ, with σ independent of *k*. Still only computed: the linear form of β, and the exact symmetry when *d*<sub>2</sub>(*c*<sub>0</sub>) = 0.

## Agent B: a Hecke-type form of *d*<sub>2</sub>, and the law modulo 7

[`B/`](B/REPORT.md). With the Smith form *E* − *I* = *U* · diag(2, 392) · *V* and *Vf* = (14*z*, *Y*):

- **exact reduction** (**written proof**; checked on 43,578 out of 43,578 values, again by the main session): *d*<sub>2</sub> = 28[Ψ(*z*, 14*Y*) − Ψ(14*z*, *Y*)] − 10(30786*z*² + 123355*zY* + 165186*Y*²). The non-polynomial part is 1120*Y*²[196 *s*<sub>3</sub>(*z*, 14*Y*) − *s*<sub>3</sub>(14*z*, *Y*)], a Hecke-type difference of Dedekind–Apostol sums of order 3 (weight 4);
- *c* is admissible exactly when *z* and *Y* are coprime and both prime to 14 (**written proof**);
- **the law modulo 7** (**written proof**; checked on all 43,578 values, again by the main session): *d*<sub>2</sub>/240 ≡ 2*t* − *t*<sup>−1</sup> (mod 7), with *t* = *zY*. This proves the residues 0, ±1, and confines a zero to *zY* ≡ ±2 (mod 7). The divisibility by 240 is still only computed;
- **negative**: no *p*-adic obstruction for *p* = 2, 3, 5, 7, no forbidding congruence, no anisotropic form, and no real-analytic bound alone. The literature found gives upper bounds only; a real bibliographic check is still needed.

So the open question is now: is 196 *s*<sub>3</sub>(*z*, 14*Y*) − *s*<sub>3</sub>(14*z*, *Y*) never equal to the explicit cubic fraction of the report, for coprime *z*, *Y* prime to 14?

## Agent Z: a zero and the parabolic symmetry

[`Z/`](Z/REPORT.md). Results (**written proofs**, not Lean; identities checked again by the main session, 18 and 23 cases):

- **closed formula** for *D*(*P*<sup>*k*</sup>*c*, *P*′<sup>*k*</sup>*c*′) in terms of *D*<sub>*c*</sub>, *D*<sub>*c*<sub>0</sub></sub> and one more coefficient Λ, itself given by the mirror of `Mirror.lean`; hence the term *s* of the parabolic law explicitly, *s* = *a*<sub>2</sub>*b*<sub>2</sub>(*d*<sub>2</sub>(*c*<sub>0</sub>) + *d*<sub>3</sub>(*c*<sub>0</sub>)) + (*a*<sub>1</sub>*b*<sub>2</sub> + *a*<sub>2</sub>*b*<sub>1</sub>)*d*<sub>2</sub>(*c*<sub>0</sub>), with *d*<sub>3</sub> the next coefficient of *D*<sub>*c*<sub>0</sub></sub>; this proves the linearity of β seen by agent O;
- *D*<sub>*c*<sub>0</sub></sub> ≡ 0 (a true soil) **if and only if** *M*ρ(*P*<sub>*c*<sub>0</sub></sub>) = ρ(*P*<sub>*c*<sub>0</sub>′</sub>)*M*; then *P* is an exact symmetry: *D*<sub>*P*<sup>*k*</sup>*c*</sub> = ±*u*<sup>*j*</sup>*D*<sub>*c*</sub> for every admissible *c*;
- if only *d*<sub>2</sub>(*c*<sub>0</sub>) = 0, then *P* is a symmetry exactly when *d*<sub>3</sub>(*c*<sub>0</sub>) = 0. In every fertile class tested, every zero of *d*<sub>2</sub> is a true soil (3,059 out of 3,059 and 57,831 out of 57,831, **computed**), so this case never occurs; **conjecture**: *d*<sub>2</sub>(*c*) = 0 forces *D*<sub>*c*</sub> ≡ 0;
- **negative for the twins**: a soil is the same thing as a coincidence (`dna_iff`), so the symmetry restates the open problem without going round it. The necessary form det *M* = *F F̄* (with *F* of degree 26 and *F*(±1) = 28) holds, as in the fertile classes. A soil would make the level 1,680 a union of orbits of ⟨*E*, *P*⟩, hence infinite, which is consistent with the data.

## The bridge with quantum rationals, and a topological form of *d*<sub>2</sub>

Four agents (**Q**, **Q-lean**, **LQ**, **K**); main results checked again by the main session.

- **Our quantum vectors are the quantum rationals of Morier-Genoud and Ovsienko** (**checked by Lean**, `lean/QRational.lean`, theorem `conj_rep`): with *q* = *u*², ρ(*g*)*e*<sub>1</sub> = (*v*<sub>0</sub>, *v*<sub>1</sub>) gives [*g*·∞]<sub>*q*</sub> = *v*<sub>0</sub>/(*u v*<sub>1</sub>) ([`Q-lean/`](Q-lean/REPORT.md)).
- [`Q/`](Q/REPORT.md) (**written proofs**, checked on 43,578 and 3,000 points): *D*<sub>*c*</sub>(*u*) vanishes identically exactly when the homography *M* sends *u*[*c*]<sub>*q*</sub> to *u*[*c*′]<sub>*q*</sub>; *d*<sub>2</sub> follows from Ovsienko's second-order coefficient *B*(*x*), which gives again the formula of agent W; and *d*<sub>2</sub> is, up to an explicit non-zero factor, the second-order coefficient of κ<sub>*M*</sub> − cr<sub>*q*</sub>(*c*, *c*′; ξ<sub>+</sub>, ξ<sub>−</sub>), a *q*-cross-ratio in Ovsienko's sense with the two fixed points of *E* (one step uses a result of Leclere and Morier-Genoud not checked again). A reformulation, not a proof.
- [`K/`](K/REPORT.md): *D*<sub>*c*</sub>(*u*) = Σ(*B*) − *u J*(*A*) exactly, for two explicit words *A*, *B* (**written proof**, 923 values); *u* = 1 is the point *t* = −1 of the Jones polynomial (the determinant), not *t* = 1 (**computed**, 473 fractions). Then, with *n* the common determinant and *S*<sub>22</sub>(*a*, *c*) = Σ<sub>*j*</sub> *B̄*<sub>2</sub>(*j*/*c*)*B̄*<sub>2</sub>(*aj*/*c*): *d*<sub>2</sub> = ±[30*n*²(*S*<sub>22</sub>(*b*, *n*) − *S*<sub>22</sub>(*a*, *n*)) − 2*n* + 2/*n*] (fitted on *c* < 30, checked exactly on 1,200 other fractions, 60 values of the twins and 700 of fertile classes, again by the main session; now a **written proof** by agent P, below). Through a sum of cosecants this reads (**computed**) as a difference of the summed squared Reidemeister torsions of the two lens spaces *L*(*n*, *a*) and *L*(*n*, *b*), the double branched covers: *d*<sub>2</sub> ≠ 0 would mean 𝒯(*L*(*n*, *b*)) − 𝒯(*L*(*n*, *a*)) ≠ (*n*² − 1)/60. Still a **conjecture**, but now a statement about two lens spaces with the same fundamental group.
- [`LQ/`](LQ/REPORT.md), the literature: no statement that *d*<sub>2</sub> never vanishes, and no proof or disproof of the conjecture of Lawrence and Rosenstein. Useful tools: Ovsienko's *q*-cross-ratio (2026), the Hecke relations for Apostol's sums, Girstmair's work on equal Dedekind sums.

## Agent T: one equation, and a warning

[`T/`](T/REPORT.md).

- **The relation between the two knots** (**written proof**; checked for 6 classes): *Ae*<sub>1</sub> − *Be*<sub>1</sub> = ±*m e*<sub>1</sub>, so *b* ≡ *Y* and *a* ≡ *Y* + *m* (mod *n*) with *mY*² − (tr *E* − 2)*Y* + *m* ≡ 0 (mod *n*). For the twins, *d*<sub>2</sub> = 0 becomes one equation in one variable: *C*(*n*, *Y*) − *C*(*n*, *Y* + 28) = 4(*n*² − 1)/15, with 28*Y*² + 786*Y* + 28 ≡ 0 (mod *n*) and *C* the cosecant sum of agent K (from K's computed formula).
- **The class is not seen by (*m*, tr *E*)**: the fertile class (2,2,5,5,5) has the same *m* = 28 and tr *E* = −784. What separates them is the class of the binary quadratic form [*n*, 2*mY* − *t*, ·] of discriminant 614,660 (**computed**).
- **Negative, and important** (**computed**, checked again by the main session on 3 cases): without the constraint of the class, the cosecant equation has **accidental solutions** that are not coincidences (29 found, the first at *n* = 601). So no argument based on the size or the arithmetic of these sums alone can prove *d*<sub>2</sub> ≠ 0; it must use the class. No obstruction modulo *n*² either (a congruence modulo *n*², analogous to Jabuka–Robins–Wang, holds automatically).
- In the fertile classes tested, all 162 zeros of *d*<sub>2</sub> are complete coincidences *D*<sub>*c*</sub> ≡ 0. **Conjecture T2**: inside a fixed class, *d*<sub>2</sub> = 0 only for a coincidence. The question for the twins would then be combinatorial (no coincidence at all), not analytic.

## Agent P: the formula with *S*<sub>22</sub> is proved

[`P/`](P/REPORT.md) (**written proof**; every intermediate identity checked exactly by computer, again by the main session: `verify.py`, steps E1 to E9, and `threeterm.py`). For γ = (*a b*; *c d*) with *c* ≠ 0, the second logarithmic derivatives at *u* = 1 are κ<sub>2</sub>(Σ) = 60|*c*|*S*<sub>22</sub>(*a*, *c*) − 11/3 + 2/*c*² and κ<sub>2</sub>(*J*) = 60|*c*|*S*<sub>22</sub>(*a*, *c*) + 1/3 − 2/*c*². The proof goes by induction on words in *S* and *T*, after conjugating by the rotation *e*<sup>*xS*</sup> (*u* = *e*<sup>*x*</sup>), and needs a three-term reciprocity *n*²*S*<sub>22</sub>(*p*, *n*) − *p*²*S*<sub>22</sub>(*q*, *p*) − *q*²*S*<sub>22</sub>(*p*, *q*) = ((*p*² + *pq* + *q*²)² + 1)/(60*pqn*), *n* = *p* + *q*, proved by Rademacher's method (Fourier series, partial fractions, ζ(2) and ζ(4)). There is no simple two-term reciprocity. Hence the formula of agent K, *d*<sub>2</sub> = ε[30*n*²(*S*<sub>22</sub>(*b*, *n*) − *S*<sub>22</sub>(*a*, *n*)) − 2|*n*| + 2/|*n*|], is now a **written proof**, not only a computation. For Lean, everything is finite algebra except the three-term relation, which needs double series.

## Agent F: class groups and genera do not separate the twins

[`F/`](F/REPORT.md) (with cypari2). *D* = *m*⁴ + 4 is the discriminant of *E*.

- For each *m*, the census contains exactly all conjugacy classes of *E* in GL<sub>2</sub>(ℤ) (**computed**, 34 values of *m*). For *m* = 28: *D* = 614,660, 88 words, class group ℤ/22 × ℤ/2, 4 genera. The twins are two inverse classes of order 22, outside the principal genus; the fertile cousin (2,2,5,5,5) is the class of order 2 of the ramified ideal above 5.
- **Negative** (**written argument** and **computed**): neither the order, nor the genus, nor being principal, nor the content predicts GIVES, NONE or OPEN over the 1,309 classes. The twins have the same order and genus as the fertile class (1,1,1,2,1,2,1,2,6).
- **A genus obstruction, partial** (**written proof**, from the formula of agents K and P): if *d*<sub>2</sub> = 0 then 5 divides 12*n*(*n*² − 1); so in a class where the genus character χ<sub>5</sub> is −1, every zero has 5 | *n*. It does **not** apply to the twins (χ<sub>5</sub> = +1), and no other modulus tried forbids a zero for them.
- **Scale** (**computed**): the twins have no zero on their 1,036 admissible pairs (*n*, *Y*) with *n* ≤ 200,000. This is only moderate evidence: the fertile class (1,1,1,7,9) (*m* = 15) has its first coincidence at *n* = 56,281, its 270th pair.

## Agent G: the Farey strip of the axis of *E*

[`G/`](G/REPORT.md). The strip is the set of vertices of the Farey triangles crossed by the axis of *E* (the convergents and intermediate fractions of the fixed point [*w̄*]); it is stable under *E* and finite modulo *E* (**written proof**), so testing it is a finite exact computation.

- Rule B, "the first soil is an admissible vertex of the strip, and so is its partner", holds for 124 of the 166 fertile classes (**computed**). For the cousin (2,2,5,5,5), the soil 5/2 = [2;2] and its partner [2;2,5,5] are prefixes of the word.
- **The twins and their mirror have no admissible vertex in their strip at all**, for every rotation of the word (**computed**, exact; checked again by the main session). So rule B gives no candidate.
- **But this is not a proof**: 18 fertile classes also have no admissible vertex in their strip (for instance (3,3,3,5,5) and (1,1,1,2,1,2,1,2,6)), and their soils lie at Farey distance at least 1 from the strip (agent H below corrects "1 or 2": some are at distance 3 to 5). The first layer around the twins' strip (about 19,000 admissible points, |*k*| ≤ 10⁴) has no zero of *d*<sub>2</sub> (**computed**).
- Reversing the word transposes *E*; the twins are not reversible (their class and the mirror's are inverse), the cousin is, but 100 fertile classes are not reversible either (**computed**): no conclusion.
- Next step: bound the Farey distance of the soils to the strip for the 18 "off-strip" fertile classes; a bounded rule (layer 2) would give a finite test for the twins (**conjecture**).

## Agent H: the layers around the strip, and no finite test

[`H/`](H/REPORT.md).

- **Method** (**written proofs**, lemmas H1–H2): the Farey distance to the strip is computed exactly; along each line of Farey neighbours *g*<sub>0</sub> + *j f*<sub>*p*</sub> of a strip vertex *p*, a power of the parabolic matrix fixing *p* preserves admissibility, and *d*<sub>2</sub> is ± an explicit polynomial (degree ≤ 3) in the parameter on each residue class. So each infinite line of layer 1 reduces to the integer roots of explicit polynomials, found by exact factorisation.
- **The twins** (**computed exactly**, for the 10 rotations of the twins and of the mirror, checked again by the main session): **no zero of *d*<sub>2</sub>, hence no soil, at Farey distance ≤ 1 from the strip, for every parameter.** At distance 2, none through a layer-1 vertex of parameter ≤ 200. The same method finds the soil of the cousin (2,2,5,5,5).
- **Fertile classes** (**computed**, exact): minimal distance of a soil to the strip 0 for 124 classes, 1 for 20, 2 for 16, and at least 2 for 6 classes whose best known soils are at distance 3, 4 or 5 (for instance (1,1,1,7,9)). All zeros met are soils.
- **Negative**: the natural bounded rule ("a soil at distance ≤ 2 with a small parameter") is false on 6 fertile classes, and the twins look like these. So **no finite test**, even conditional, comes out of the strip. Layer 2 reduces to integer points on explicit curves of bidegree ≤ (3, 3), which would need effective Siegel or Runge-type bounds.

## Agent X: the twins against the hardest fertile classes, and the exact mirror

[`X/`](X/REPORT.md).

- **The mirror class, exactly**: the mirror word *w*\* has matrix *E*<sup>T</sup> = −*SE*<sup>−1</sup>*S*<sup>−1</sup>, and *c* ↦ *c*\* = −1/*c*′ sends admissible points of *w* to those of *w*\* (an involution exchanging *c* and *c*′). Then *D*\*<sub>*c*\*</sub>(*u*) = ±*u*<sup>*k*</sup>*D*<sub>*c*</sub>(*u*), so *d*<sub>2</sub>\*(*c*\*) = ±*d*<sub>2</sub>(*c*): **written proof** for the 15 classes of the table (one matrix identity checked exactly class by class), computed on 280 points; a general proof is not written. So the "compatibility vector" (*d*<sub>2</sub>(*c*), *d*<sub>2</sub>(*Ec*), *d*<sub>2</sub>(*E*<sup>−1</sup>*c*), *d*<sub>2</sub>(*c*\*)) is (*x*, −*x*, −*x*, ±*x*): nothing new.
- No soil of the twins has min(*d*(*c*), *d*(*c*′)) ≤ 1 (exact, from agent H and the mirror). The apparent mirror asymmetry seen by H came from measuring *d*(*c*) and not *d*(*c*′).
- **Negative** (**computed**, on all 1,309 classes): three properties separate the twins from the 6 far fertile classes (no admissible strip vertex, gcd of the *d*<sub>2</sub> equal to 240, only 3 residues of *d*<sub>2</sub>/gcd mod 7), but even together they also hold for 15 sterile classes and **2 fertile classes**: (1,1,1,2,1,2,1,2,6) and its mirror. These two have the same *m* = 28, order 22 and genus as the twins, and a soil at distance 1.
- **Working conjecture**: the true witness for the twins is (1,1,1,2,1,2,1,2,6), not the 6 far classes. Aside (**computed**, 200 points per class): 103 sterile classes have a modulus *p* ≤ 13 where the residue 0 of *d*<sub>2</sub> never appears; no fertile class does, and the twins do not either.

## Agent E2: parity, a theorem for 571 classes

[`E2/`](E2/REPORT.md). *E* mod 2 lies in GL<sub>2</sub>(𝔽<sub>2</sub>) ≅ *S*<sub>3</sub>, and its type is read on the word (**written proof**): an involution exactly when the sum of the word is even (571 classes), the identity when the sum is odd and *m* even (367 classes, the twins among them), of order 3 when the sum and *m* are odd (371 classes).

- **Theorem** (**written proof**; the finite core **checked by Lean**, `E2/E2Parity.lean`, decided by the kernel, no `sorry`, no `native_decide`; compiled again by the main session): **if the sum of the word is even, then *d*<sub>2</sub>(*c*) is odd for every admissible *c***, so there is no coincidence: the 571 classes are sterile, for one uniform reason. The proof reduces ρ modulo (2, (*u* − 1)³), which depends only on the matrix mod 4, and uses one Cayley–Hamilton relation. The link between this finite computation and `DL` is now also in Lean (`lean/E2Bridge.lean`, theorem `d2_odd`, 495 lines, see [`E2/LEAN-BRIDGE.md`](E2/LEAN-BRIDGE.md)); only the equivalence "even word sum ⟺ involution mod 2" stays a written proof. These 571 classes were already excluded one by one by the census; the new point is a single reason.
- If the sum is odd, 4 divides *d*<sub>2</sub> (**written proof**, exhaustive check mod 8 in Python); 16 | *d*<sub>2</sub> is a **conjecture** (29,254 values). Checked on all 1,309 classes, 40 points each, no exception (**computed**).
- **Negative for the twins** (**written proof**): in the neutral type, the 2-adic conjugacy class of *E* is determined by *m* alone, and six fertile classes share *m* = 28 with the twins; so no 2-adic invariant of *E* can exclude them. Whatever distinguishes them must come from another prime or from a non-local invariant.

## Agent PH: the "phases"

[`PH/`](PH/REPORT.md). Expanding log Σ and log *J* at *u* = 1 further (cumulants κ<sub>3</sub>, κ<sub>4</sub>, …):

- the even cumulants are invariant under *a* ↦ ±*a*<sup>±1</sup> (an "intensity"); the odd ones change sign under the mirror (a "phase", tied to orientation). κ<sub>3</sub>(*J*) = 240(*S*<sub>13</sub> + *S*<sub>31</sub>)(*a*, *c*) and κ<sub>3</sub>(Σ) = 240(*S*<sub>13</sub> − *S*<sub>31</sub>)(*a*, *c*), with *S*<sub>13</sub> Apostol's *s*<sub>3</sub> and *S*<sub>31</sub>(*a*, *c*) = *S*<sub>13</sub>(*a*<sup>−1</sup>, *c*) (**computed**, checked exactly on 936 held-out fractions; the third-order deformation is a coboundary, **written proof**, but the mixed reciprocity that would close the proof is still open);
- **the phase separates the accidental solutions** (**computed**, checked again by the main session): the 29 accidental solutions of agent T all fail at order 3, while the 394 true coincidences match at orders 3, 4 and 5. Up to *n* ≤ 2,000, the triple (κ<sub>2</sub>, κ<sub>3</sub>, κ<sub>4</sub>) separates them all (**conjecture** PH1: it always does). Example: for *n* = 161, Σ(51/161) = *F G* and *J*(34/161) = *F Ḡ*, same modulus on the unit circle, different phase;
- **negative for the twins**: at the points where |*d*<sub>2</sub>| = 1,680, the order-3 gap is non-zero too, but no law (sign, parity, congruence mod 7) forbids a simultaneous vanishing. κ<sub>3</sub> is not a combination of the quadratic phase sums of Chern–Simons theory; the useful phase is the argument of the torsion, of Dedekind/η type, as in the term in *s*(*q*, *p*) of Jeffrey (1992).

## Agent S2: no soil for the twins up to *n* = 10<sup>11</sup>

[`S2/`](S2/REPORT.md).

- **Method** (**written proofs**): *d*<sub>2</sub> computed exactly in *O*(log *n*) from the cocycle lemma of agent P with a rounded Euclidean algorithm (128-bit integers, in C); the pairs (*n*, *Y*) of a class enumerated exhaustively as the primitive representations by a form of the class, one per orbit of proper automorphs, in an exact fundamental domain; any zero certified by computing *D*<sub>*c*</sub> exactly.
- **Validation** (**computed**, run again by the main session): pair by pair identical to agent F's brute force for *n* ≤ 200,000 on 6 classes; the known soils are found again, including (1,1,1,7,9) at *n* = 56,281. The main session also checked exactly *D*<sub>*c*</sub> ≡ 0 for three soils found: (2,2,5,5,5) at *c* = 4195/1706 (*n* = 235,195, which corrects agent F: the cousin has 407 zeros for *n* ≤ 10<sup>9</sup>), (1,1,1,7,9) at 161/128, (1,4,8,3,5) at 146/257.
- **Result** (**computed**): for the twins and for their mirror, **516,767,887 pairs each with *n* ≤ 10<sup>11</sup>, and no zero of *d*<sub>2</sub>**. All values are multiples of 240 and fall on discrete levels (*d*<sub>2</sub>/240 = ±7, ±20, ±34, …); level 0 never appears, and \|*d*<sub>2</sub>\| ≥ 1,680 throughout. Every fertile class has level 0, more and more often.
- Two completeness assumptions, first only computed, are now **written proofs** for *m* = 28 (agent CP, below): every soil of the twins has its pair (*n*, *Y*) in the twins' form class, and gcd(*n*, 28) = 1. The filter 5 | 12*n*(*n*² − 1) is a necessary condition for *d*<sub>2</sub> = 0 (also proved).

## Agent CP: the far search is complete

[`CP/`](CP/REPORT.md) (**written proofs**, every step also checked exactly; gcd(*n*, 28) = 1 checked again by the main session on 2,107 random admissible points).

- With *F*′ = *Af*/*m*, *n* = det(*F*′, *f*) and *Y* defined by *f* ≡ *Y F*′ (mod *n*), the form of *E* in a suitable basis is [−*mn*, 2*mY* − *t*, −*R*/*n*] with *R* = *mY*² − *tY* + *m*; so *n* | *R* always.
- An odd prime dividing *m* never divides *n*; for even *m*, *n* is odd exactly when the content of *E* − *I* is even. For the twins and the mirror, gcd(*n*, 28) = 1 always: skipping the other pairs lost nothing.
- The form class of (*n*, *Y*) depends only on *E* when *m* = 28; conversely every pair of that class with gcd(*n*, *m*) = 1 comes from an admissible *c*, and the *c* with the same (|*n*|, *Y*) form one orbit of ⟨±*E*⟩, the whole centraliser (one step, that λ is the fundamental unit of the order of discriminant 153,665, is computed with PARI). So the 516,767,887 pairs of agent S2 are **exactly** the admissible pairs with *n* ≤ 10<sup>11</sup>, each orbit counted once.
- **Consequence**: "no coincidence for the twins with *n* ≤ 10<sup>11</sup>" now rests only on proofs and on the computation itself, no longer on assumptions.
- **Warning for other classes** (**computed**, the rule proved): gcd(*n*, *m*) = 1 fails when *m* is even and the content is odd (then *n* ≡ 2 mod 4), and for *m* ≡ 2 (mod 4) with even content most words have 3 form classes, not one. An S2-type search for those *m* must take this into account.

## Agent LV: the levels of *d*<sub>2</sub>, and "pumping" families

[`LV/`](LV/REPORT.md) (all **computed** unless stated).

- **Levels** *k* = *d*<sub>2</sub>/240 of the twins (*n* ≤ 10<sup>11</sup>): 7, 20, 34, 48, 50, 57, 63, 98, 99, 105, …: 34 levels up to 400, each reached 2 to 67 times; 0 never. The fertile classes have **different** level sets, not "the twins' levels plus 0".
- **Congruence laws** (no exception on S2's data): *k* mod 7 is a function of *n* mod 7 (the same table for the twins and for the cousin (2,2,5,5,5), which share (*m*, tr *E*)), and *k* mod 4 is a function of *n* mod 16. **Negative**: they do not exclude 0, and no binary quadratic form represents the levels.
- **Why each level comes back** (main result): "pumping" families in the continued fraction of *Y*/*n*. With the blocks *A* = (1,1,10,1) and *B* = (10,1,1,1), the words *H A*<sup>*j*+1</sup> *C B*<sup>*j*</sup> *T* stay in the twins' class with *d*<sub>2</sub> **exactly constant** (checked for *j* ≤ 7, *n* up to 10<sup>26</sup>; run again by the main session for the levels 7 and −841). Each step multiplies *n* by about 1,154 = λ², λ + 1/λ = 34: neither a parabolic orbit nor ⟨*E*⟩. Such families exist in every class tried, and the zeros of the fertile classes come in such families too.
- **Proposed route to 0 ∉ *L*** (**conjecture** LV1 and a strategy, not done): prove that the blocks are neutral (a finite identity of the cocycle of agent P along the blocks), reduce every pair to a "core" without a pumpable pair, and show that |*d*<sub>2</sub>| grows with the size of the core; then 0 ∉ *L* would be a finite check.

## Agent PU: the pumping blocks are neutral, but there is no finite set of cores

[`PU/`](PU/REPORT.md).

- **A compact formula** (**written proof**, checked on 15,000 pairs of 5 classes): an admissible pair corresponds to γ ∈ SL<sub>2</sub>(ℤ) and *U* = (28 *r*; 0 28) with *r* ≡ 2*n*<sup>−1</sup> (mod 28), and *d*<sub>2</sub> = *F*<sub>1</sub>(γ) − *F*<sub>1</sub>((γ + *U*)*J*) + *r* − 2*n*, *J* = diag(1, −1), with *F*<sub>1</sub> the cocycle value of agent P.
- **The families of agent LV are two-sided pumps** γ ↦ *G*<sub>1</sub>γ*G*<sub>2</sub> with *G*<sub>1</sub>*UG*<sub>2</sub> = *U*; the class and admissibility are preserved for every *j* (**checked by Lean**, `PU/PUBlocks.lean`: the generic pump lemma, and for the family of level 34 the matrix of the word and its determinant and trace for every *j*; compiled again by the main session against the project; the last step to admissibility of (*n*, *Y*) uses agent CP, written proof).
- **Neutrality** (**written proof** plus a finite computation): along any two-sided pump, *d*<sub>2</sub>(*j*) = β + α*j* + *p*λ<sup>2*j*</sup> + *p*′λ<sup>−2*j*</sup>; so *d*<sub>2</sub> is constant for every *j* as soon as it is equal for *j* = 0, 1, 2, 3. The families of levels 34, 7 and −841 are therefore neutral for every *j* ≥ 0 (exact computation up to *j* = 30, *n* ≈ 10<sup>100</sup>; run again by the main session).
- **Negative** (**computed**): reducing every pair to a "core" without a pumpable pair leaves 5,264 cores out of 6,078 pairs (*n* ≤ 10<sup>11</sup>), at every scale; the smallest |*d*<sub>2</sub>/240| on cores stays 7. So steps 2 and 3 of LV's strategy are false with these pumps, and 0 ∉ *L* stays **open**.

**The silver ratio in the pumps** (main session, `PU/silver.py`, output `PU/silver.txt`, **computed**). A pump block of trace 34 and determinant 1 has eigenvalue 17 + 12√2 = (1 + √2)⁴, a power of the silver ratio. Among the neutral pumps found in S2's data: 245 of the 250 of the twins have trace 34, and so do all 50 of the fertile witness (1,1,1,2,1,2,1,2,6) (blocks (1,1,10,1) and (7,1,2,1), both of trace 34). But it is **not universal**: the fertile class (1,4,8,3,5), also with *m* = 28, pumps with trace 62, eigenvalue (4 + √15)², and the cousin (2,2,5,5,5) shows no common field. So √2 is shared by the twins and their closest fertile witness, not by all classes; whether this means anything is open.

## Agent W2: the twins against their fertile witness

[`W2/`](W2/REPORT.md) (all **computed** unless stated). The fertile witness (1,1,1,2,1,2,1,2,6) shares with the twins *m* = 28, class-group order 22, the genus and the √2 pump clock.

- The witness has 236 zeros of *d*<sub>2</sub> for *n* ≤ 10<sup>9</sup>; 182 of them carry a neutral pump of block (7,1,2,1), but the zeros are not a union of a few families (233 cores). Its smallest core is (*n*, *Y*) = (85, 24), a true coincidence (certified again by the main session: two fractions, *D*<sub>*c*</sub> ≡ 0 and Σ(*B*) = *u J*(*A*) exactly), with two pumps of trace 34.
- **A precise difference**: these pumps have τ = tr(*XG*) = 44 and disjoint axes; the twins' tight pumps have τ = −44 and crossing axes. **No matrix *X* of the twins' class (nor of the mirror) admits an integer *G* of trace 34 with tr(*XG*) = 44** (search over the 8 primitive cycles of trace 34 with |*x*| ≤ 5·10<sup>7</sup>, counts stable when the bound grows), and conversely. So the exact shape of the witness's core does not exist for the twins. In the class group ℤ/22 × ℤ/2 the witness is (4,1), the twins (14,1); the primes 2,281 and 79 appearing in the Gram determinants fall in ± twice each class (conjecture W2a, now **proved** by agent MK below).
- **Rational conjugators** *P* with *P E*<sub>witness</sub> = *E*<sub>twins</sub>*P* exist (smallest |det *P*| = 35); if gcd(det *P*, 28) = 1, *P* sends admissible points to admissible points (**written proof**, checked 36,645/36,645), but *d*<sub>2</sub> is not transported: the images of the witness's soils have non-zero levels.
- **Negative**: the twins also have pumps with disjoint axes, only far away, and a zero of (1,4,8,3,5) carries a pump with crossing axes; so "crossing or disjoint" does not separate fertile from sterile. No candidate counterexample appears, and 0 ∉ *L* stays **open**.

## Agent MK: the Markoff-type surface and a class-group criterion

[`MK/`](MK/REPORT.md).

- **Fricke relation for our pairs** (**written proof**; checked on 20,000 pairs, and again by the main session on 2,000 random pairs): for det *X* = −1 and det *G* = 1, tr[*X*, *G*] = −*x*² + *y*² − *z*² + *xyz* − 2, with (*x*, *y*, *z*) = (tr *X*, tr *G*, tr *XG*): a twisted Markoff-type cubic surface.
- **Theorem MK1** (**written proof**): for a fixed *X*, the *G* ∈ SL<sub>2</sub>(ℤ) with traces (*y*, *z*) correspond to elements of norm −*g* in an explicit ideal attached to the class of *X*, plus a congruence; this gives an exact finite test. **MK2**: *G* is a two-sided pump exactly when the element lies in a smaller ideal, so 784 divides κ − 2 for every pump.
- **Conjecture W2a is proved**: the witness's core point needs an ideal of norm 2,281 in a class that the twins' class cannot reach (PARI for the class computation), and conversely for the twins' point (norm 79). So W2's bounded search becomes a proof.
- **MK3** (**written proof**): whether a point can be realised depends only on the class of *X*; the admissible *X* of a class form one orbit of Γ<sub>0</sub>(28)<sup>±</sup>. Consequence: **no invariant (*x*, *y*, *z*, κ) can separate soils from non-soils inside a class.**
- **Negative for the twins** (**computed**): they can realise some soil points of fertile classes (45 of 91 of (1,27,27), 3 of 39 of the witness), and have no zero there (the corresponding pumps are not neutral). The class obstruction works point by point for small cores, not as a structural reason for sterility.
- **Literature** (checked online): Ghosh–Sarnak (arXiv:1706.06712), Colliot-Thélène–Wei–Xu (arXiv:1808.01584) and Mishra (arXiv:2408.06846) study integral points on *x*² + *y*² + *z*² − *xyz* = *k*; our question (a twisted surface, *x* fixed, lifting to pairs of matrices in a given class) is different, and their Hasse-failure results do not apply directly.

## The double zero in Lean (agent LZ), and a heuristic (main session)

- [`LZ/`](LZ/REPORT.md): **the double zero is checked by Lean** (`lean/DoubleZero.lean`, `DL_double`, `DL_double_mirror`): for every partner pair, *D* is divisible by (*u* − 1)², so the hypothesis of `mirror_d2`, `d2_odd` and `d2_even` is now a theorem, and *d*<sub>2</sub>(*E*·*c*) = −*d*<sub>2</sub>(*c*) holds without hypothesis. Method: work in ℤ[*u*<sup>±</sup>]/((*u* − 1)²), where the first-order deformation of ρ is a coboundary.
- [`HE/`](HE/README.md): is the absence of level 0 surprising? Only 19 % of the small values allowed by the mod-7 law are ever reached, so 0 being missing is not in itself a strong signal; but new levels keep appearing slowly (3 to 5 per decade of *n*), so this heuristic cannot exclude a late zero either.
- [`L7/`](L7/REPORT.md): **the mod-7 law of the twins is checked by Lean** (`lean/L7Mod7.lean`): *d*<sub>2</sub>·*n* ≡ 2 − 4*n*² (mod 7), so *d*<sub>2</sub> ≠ 0 unless *n* ≡ ±2 (mod 7), and *k* = *d*<sub>2</sub>/240 ≡ *n*<sup>−1</sup> − 2*n*, the table found by agent LV. The reduction of ρ mod (7, (*u* − 1)³) does not factor through SL<sub>2</sub>(ℤ/49), but the first-order deformation is an exact coboundary and the second-order terms of the columns drop out; the finite core (1,764 cases) is decided by the kernel. Only the case *n* ≡ ±2 (mod 7) remains open.

## Agent MF: Eisenstein or cusp forms? Purely Eisenstein

[`MF/`](MF/REPORT.md) (report in French; results checked again by the main session: `t1_cocycle.py` and `t2_hecke.py` rerun, identical outputs).

- **The group** (**written proof**): *d*<sub>2</sub> moves by a cocycle under Γ′ = SL<sub>2</sub>(ℤ) ∩ *R*<sup>−1</sup>SL<sub>2</sub>(ℤ)*R* = *V*<sup>−1</sup>Γ<sup>0</sup>(196)*V*, with *R* = (*E* − *I*)/28; index 336, 24 cusps (**computed**). Γ<sup>0</sup>(14) is not enough: it does not keep admissibility.
- **The cocycle** (**written proof**; 300/300 **computed**): *d*<sub>2</sub>(γ*f*) − *d*<sub>2</sub>(*f*) = 28(*P*<sup>*R*</sup> − *P*)<sub>γ</sub>(*f*) + δ*q*<sub>γ</sub>(*f*), where *P* is the level-1 Eisenstein cocycle with values in binary quadratic forms (weight 4).
- **Purely Eisenstein** (**computed** exactly on the 114 Schreier generators, read through Eichler–Shimura): the class is non-zero and is an eigenvector of *T*<sub>3</sub>, *T*<sub>5</sub>, *T*<sub>11</sub> with eigenvalues 1 + *p*<sup>3</sup> = 28, 126, 1332. So no weight-4 cusp form (levels 7 to 196, dimensions 0 to 72, from PARI) contributes. Its boundary vanishes exactly at the 6 admissible cusps.
- **Negative** (**computed**): the cohomology class is the same for the twins, the fertile witness (1,1,1,2,1,2,1,2,6) and the cousin (2,2,5,5,5). Modular forms do not separate fertile from sterile classes; what separates them is a class-specific integer quadratic form *Q*<sub>cl</sub> (*d*<sub>2</sub> = 28[Ψ(*z*,14*Y*) − Ψ(14*z*,*Y*)] + *Q*<sub>cl</sub>(*z*,*Y*): **written proof** for the twins, **computed** for 5 other classes of *m* = 28).
- **Reduction** (**written proof**): the admissible points form 6 orbits of Γ′, labelled by *t* = *zY* mod 7, and *E* sends *t* to −*t*. By the mod-7 law only the orbit *t* = ±2 can carry a zero, the orbit of *f*<sub>1</sub> = (−5, 17), where *d*<sub>2</sub> = ±1680. So **the twins are sterile ⟺ *C̃*<sub>γ</sub>(*f*<sub>1</sub>) ≠ −*d*<sub>2</sub>(*f*<sub>1</sub>) for every γ ∈ Γ′**, one cocycle equation on one orbit. This gives no lower bound; *d*<sub>2</sub> ≠ 0 stays a conjecture.
- **Literature** (checked online): Stucker–Vennos–Young (arXiv:1907.01524) and Tranbarger (arXiv:2512.17139) assume non-trivial primitive characters, ours is trivial; Nguyen–Ramirez–Young (arXiv:2008.06077) treat a weight-2 analogue; Murakami (arXiv:2602.16159) is a possible lead, not tried.

## Agent MU: the lead of Murakami (Eichler integrals), a clean formula but no bound

[`MU/`](MU/REPORT.md) (report in French; `mu1_rademacher.py`, `mu1b_poly.py` and `mu4_classes.py` rerun by the main session, identical outputs).

- **A Rademacher-type reciprocity for the cubic Dedekind-type sum *s*<sub>3</sub>** (**computed**, 0 failure on 223 pairs; found by interpolation, no written proof). Its last term is the term of Murakami's generalised Dedekind sums (arXiv:2602.16159).
- ***d*<sub>2</sub> = *Y*<sup>2</sup>·*G*(*z*/*Y*)**, with *G* an explicit combination of *S*<sub>3</sub>(*x*/14), *S*<sub>3</sub>(14*x*) and a cubic polynomial (**written proof**, from agent B; **computed** 500/500). Under the group that keeps admissibility, *G* changes by an explicit quadratic polynomial, which is agent MF's cocycle (**computed**, 0 failure). So the twins are sterile ⟺ one explicit value is never reached on one orbit (**written proof**, from MF).
- **Analytic form** (**computed numerically**, agreement about 10<sup>−8</sup>): *G* is the radial limit of the imaginary part of 196*Ẽ*(τ/14) − *Ẽ*(14τ), with *Ẽ* = Σ σ<sub>−3</sub>(*n*)*q*<sup>*n*</sup>, plus a cubic. There is no pole at the admissible points: *d*<sub>2</sub> is the value of a quantum modular form of weight 4.
- **Scan** (**computed**): 214,578 elements of the group, no zero, min |*d*<sub>2</sub>| = 1680, always a multiple of 1680. Small values come from cancellations between large terms; no exact sign rule.
- **Negative** (**computed**, 6 classes of *m* = 28): all have *d*<sub>2</sub> = *Y*<sup>2</sup>[*H* + *Q*<sub>cl</sub>] with the same *H* and a definite form *Q*<sub>cl</sub>; four of them are fertile and have zeros (the witness (1,1,1,2,1,2,1,2,6) at −2/11, 18/13, −46/99). So quantum modularity alone cannot exclude *d*<sub>2</sub> = 0: a proof must use what is specific to the twins' form *Q*<sub>cl</sub>. Murakami's paper (read from its arXiv page) has no bound or non-vanishing theorem.

## Agent QC (unfinished): the quadratic form of each class

[`QC/`](QC/README.md). The agent was stopped before writing its report; its scripts and outputs are published as they are, with a summary by the main session (outputs read, not recomputed). **Raw observations, nothing proved.** The class form *Q*<sub>cl</sub> is only defined up to an affine action, so its sign is not an invariant. Modulo 32 and 49 its orbit separates the twins from the four fertile classes; but no congruence forbids *d*<sub>2</sub> = 0 on the twins' orbits, and an exact obstruction test modulo *M* finds only the mod-7 law, which the fertile class (2,2,5,5,5) shares with the twins (negative).

## Agent QC2: QC finished, no local obstruction; the number 240 is not forced

[`QC2/`](QC2/REPORT.md) (report in French; `s1_orbits.py` rerun by the main session, same orbits; the gcd counts checked again on `X/scan_all.tsv`).

- **The separation is real** (**computed**): modulo 32, 49, 64, 98, 196, 224 and 1568, the orbit of *Q*<sub>cl</sub> separates the twins from the four fertile classes, with three independent sets of generators. Modulo 49 the invariant is the middle coefficient of *Q*<sub>cl</sub>, a refinement of the mod-7 law (**written proof** from two computed facts). Modulo 32 it is a two-valued label that does not show on the values of *d*<sub>2</sub>, and the fertile class (1,27,27) has the same label as the twins.
- **No local obstruction** (negative): the soil test of QC8 is the strongest possible at each modulus, one representative per orbit is enough (**written proof**), and combined moduli add nothing (Chinese remainders). On 22 moduli only the mod-7 law appears, and the fertile class (2,2,5,5,5) keeps the same allowed orbits as the twins. So, if the twins are sterile, the reason is not a congruence.
- **240 is not forced** (**computed**): over the 1,309 classes the gcd of *d*<sub>2</sub> is 3, 15, 48, 96, 240 or 480 (240 for 91 fertile classes too). For *m* = 28 it is read on *Q*<sub>cl</sub> mod 240 (40 of 40 classes agree). No link with *E*<sub>4</sub> or *E*<sub>8</sub> is established.
- **28 = 1 + 3<sup>3</sup> is a coincidence**: the Hecke eigenvalue is 1 + *p*<sup>3</sup> for every class and every *p* not dividing *m* (**written proof**, MF's argument does not use *m*; **computed** for *m* = 5, 7, 11, 28).

## Agent AR: the archimedean route, no bound, but a gap above 1680

[`AR/`](AR/REPORT.md) (report in French; started by an agent stopped by accident and finished by a second one; `ar2_sym.py` and `ar5_fertile.py` rerun by the main session, identical outputs).

- **An exact expansion** (**written proof**, checked exactly): *d*<sub>2</sub> is an explicit sum over two Euclid chains, in the style of the Barkan–Hickerson–Knuth formula for Dedekind sums. The Dedekind-plus-cubic part is symmetric in (*z*, *Y*), so *d*<sub>2</sub>(*z*, *Y*) − *d*<sub>2</sub>(*Y*, *z*) and *d*<sub>2</sub>(*z*, *Y*) + *d*<sub>2</sub>(−*Y*, *z*) are explicit quadratic forms (6 classes of *m* = 28). Not an obstruction: it holds for fertile classes too.
- **One-parameter families** (**written proof**, from MF's cocycle): along a family of continued fractions [*w*; *t*, tail] with *t* fixed mod 14, *d*<sub>2</sub> is a polynomial of degree at most 3 in *t*. The fertile zeros appear as integer roots, for example *d*<sub>2</sub> = 10(*t* − 24)(*t*<sup>2</sup> − 15*t* − 22) for the witness (1,1,1,2,1,2,1,2,6).
- **Size** (negative): the main term only dominates for *t* beyond 10<sup>7</sup> to 10<sup>12</sup>, while all cancellations seen happen at *t* ≤ 24. 106,590 infinite families of the twins near the axis have no integer root (**computed**), but the families do not reduce to a finite list (about 90 % of the polynomials are distinct).
- **A gap above 1680** (**computed**): on the 13.7 million points of the orbit with *Y* ≤ 3000 and |*x*| ≤ 30, the 13 points with |*d*<sub>2</sub>| ≤ 5040 all have |*d*<sub>2</sub>| = 1680. In the complete S2 data (*n* ≤ 10<sup>11</sup>), the levels |*d*<sub>2</sub>|/1680 start 1, 9, 14, 15, 22, …: **2 × 1680 to 8 × 1680 never occur**. All near misses lie near the two fixed points of *E*. A gap above 1680 would be stronger than *d*<sub>2</sub> ≠ 0, and perhaps more structural.
- **Negative**: two candidate obstructions fail ("no three real roots", "no rational root"). *d*<sub>2</sub> ≠ 0 stays a conjecture.

## Agent GAP: the gap above 1680 is real but says nothing about 0

[`GAP/`](GAP/REPORT.md) (report in French; `gap14_proofs.py` rerun by the main session, identical output; the control table read again).

- **The data are complete** (**computed**): all orbits of *E* up to *n* ≤ 10<sup>9</sup> for the 6 classes of *m* = 28 (10<sup>10</sup> for the twins) agree with S2, sign included; for the twins the mod-5 filter of S2 removes nothing, so the S2 data up to 10<sup>11</sup> are complete. Level 0 never occurs.
- **No congruence and no binary form** explains the levels (negative, 17 moduli; forms with |Δ| ≤ 200,000 and Δ linked to 153,665). The level set keeps growing slowly: new rare levels appear at each decade, nothing new ≤ 40 since 10<sup>8</sup>.
- **Control** (**computed**, negative for the gap as a tool): fertile classes have comparable gaps, with 0 present: the cousin has none of 1–6, (1,27,27) none of 1–230, the witness none of 3–5. In the twins' own levels, 27–34 is a longer gap than 2–8. The real difference is quantitative: small values of *d*<sub>2</sub>/(2*n*) are about 9 times rarer for the twins, on all three orbits.
- **A symmetry group of *d*<sub>2</sub>** (**written proof** from MF's cocycle plus an exact finite check): the elements of Γ′ that keep *d*<sub>2</sub> unchanged form a group of infinite index; 26 explicit elements, of traces 34, 1938, 3134, …, probably the pumps of agents PU and MK (not yet identified exactly).
- **An infinite sequence of near misses** (**written proof**, now **checked by Lean**, `lean/GapFamilies.lean`, with the two families below; scripts in [`GAP-LEAN/`](GAP-LEAN/)): *x*<sub>*j*</sub> = [−8; 1, 6, 2, (1,1,2,1,2,2)<sup>*j*</sup>] has *d*<sub>2</sub> = ±1680 for every *j*, alternating in sign. On the infinite families [−8; 1, 3, *t*] and [−8; 1, 6, *t*], |*d*<sub>2</sub>| ≥ 1680 with no level 2 to 8 (**written proof**).
- **Conjecture GAP2**: each level is a finite union of orbits of this symmetry group; then "0 is never a level" means that no core has *d*<sub>2</sub> = 0. Not easier yet: new cores appear at arbitrarily large *n* (level 9 at 2.7·10<sup>7</sup>, level 14 at 7.7·10<sup>9</sup>).

## Agent B3: the braid group view (step back, no large computation)

[`B3/`](B3/REPORT.md) (report in French; `s1_burau.py` and `s3_cyclo.py` rerun by the main session, identical outputs).

- **ρ is the reduced Burau representation of the braid group *B*<sub>3</sub>, at *t* = −*q* = −*u*<sup>2</sup>** (**checked by Lean**, `lean/Burau.lean`: `burau_T`, `burau_STS`, `rho_braid`, `rho_Delta`; that *t* = +*q* is impossible is a **written proof**): ρ(σ<sub>1</sub>) = ρ(*T*), ρ(σ<sub>2</sub>) = ρ(*STS*<sup>−1</sup>), up to a scalar and a diagonal conjugation. The Garside element Δ goes to ρ(*S*)<sup>−1</sup> and Δ<sup>2</sup> to −*I*.
- ***K*<sub>0</sub> is not a braid** (**written proof**): the twin map *g* ↦ *g̃* is the mirror σ<sub>*i*</sub> ↦ σ<sub>*i*</sub><sup>−1</sup> composed with conjugation by Δ, and *K*<sub>0</sub> is, up to a scalar, an orientation-reversing involution (the image of *W*, determinant −1). Where Φ<sub>3</sub>(*t*) = 0, *K*<sub>0</sub> has rank 1 and ρ becomes reducible.
- **The right braid of a class** (**written proof**): the closure of *h* is not a class invariant; the invariant object is the braid β lifting *E*<sup>2</sup> = *h h̃*. It is cyclically alternating, of exponent sum 0, and its closure is amphichiral. *m*<sup>2</sup> = |det(*I* − *E*)| is the number of fixed points of *E* on the torus, and the determinant of the link is *m*<sup>4</sup> (**computed**). The parity theorem reads: if the braid *h*Δ swaps two strands, the class is sterile.
- **A bridge with §9** (**written proof**, checked exactly on 10 classes): the Alexander polynomial of this link is a square, Θ<sup>2</sup>/*t*, where Θ = −tr(ρ(*h*)*K*<sub>0</sub>)/*N*<sub>6</sub>. So the trace in the palindrome condition of §9 is the square root of an Alexander polynomial.
- **No separation** (negative): components, linking numbers, Garside length, determinant, volume and symmetries (SnapPy, numerical), and the cyclotomic spectrum of Θ on 1,175 classes: nothing separates the twins from the fertile classes. One criterion found after the fact ("cyclotomic part of Θ exactly Φ<sub>2</sub><sup>2</sup>Φ<sub>4</sub><sup>2</sup>, with a non-cyclotomic rest") holds for the twins, for 0 of the 166 fertile classes and for 10 sterile ones; it is **over-fitted** and explains nothing until tested beyond *m* = 34.

## Agent TP: the "three-point" test (the Cedra analogy), negative

[`TP/`](TP/REPORT.md) (report in French; the `.npz` data files, 44 MB, are not in the repository: `tp1_data.py` recreates them in about 12 minutes). Idea, from the [Cedra](https://github.com/cedrati/cedra) project, where two quasicrystals with the same diffraction differ only in three-point patterns: maybe the twins differ from fertile classes only in a "three-point" statistic.

- **No homometry** (**computed**, whole orbits, |*n*| ≤ 10<sup>8</sup>): the mirror has exactly the twins' data, and (1,5,3,8,4) those of (1,4,8,3,5), so only 3 independent fertile controls remain; against them, one- and two-point statistics already separate the twins (the factor 9 near 0, and the profile along the axis of *E*). The Cedra situation (same pairs, different triples) does not occur.
- **These statistics see the class, not the zero** (**computed**): the three orbits of the twins have the same profile within 1 %, including the two orbits that are sterile for the local mod-7 reason. A triple statistic (sign of a bispectrum) separates, but so do 10 of 19 statistics: class fingerprints, not fertility criteria.
- **Negative**: triple products of the class forms are not class invariants (they differ between the twins and their mirror); the cubic and quadratic parts of *d*<sub>2</sub> cancel almost exactly (correlation −1.000); additive patterns in the level set give z-scores near 0.
- **A lead, found after the fact** (**computed**): along the axis, the twins' profile has almost only odd harmonics (even/odd energy 0.047, against 0.096 for the witness). To be tested only as a criterion written down before the computation, on other classes.

## Agent TI: no "torsion index" of signature type

[`TI/`](TI/REPORT.md) (report in French; `ti1_rademacher.py` rerun by the main session, identical output). The question: is there a global invariant of signature, Rademacher or eta type that is 0 for fertile classes and not for the twins?

- **All of them vanish, for a structural reason** (**written proof**): an invariant of the class that changes sign with orientation vanishes on *E*<sup>2</sup>, because *E* (determinant −1) commutes with *E*<sup>2</sup>. So the Rademacher invariant Ψ(*E*<sup>2</sup>), Meyer's function, Atiyah's eta invariant, the Hirzebruch defect and Ghys's linking number with the trefoil are all 0 (Ψ(*E*<sup>2</sup>) = 0 **computed** on the 1,309 classes, after checking the formulas on known examples). The class link is isotopic to its mirror as an oriented link, so its Levine–Tristram signatures vanish (**written proof**, not checked with a Seifert matrix).
- **Δ = Θ<sup>2</sup>/*t* for every class** (**written proof**: tr *Ê*<sup>2</sup> = (tr *Ê*)<sup>2</sup> + 2 when det *Ê* = −1), extending agent B3's check on 10 classes.
- **Negative** (**computed**, 1,230 classes including the 166 fertile ones): four criteria on the roots of Θ and related polynomials on the unit circle, written before looking at the twins, all take the twins' values on some fertile class. They recover known criteria (the "negative *t*" test, and the parity theorem).
- **Interpretation**: amphichirality kills everything odd, and what is even is already used by known tests. If something separates the twins, it is arithmetic (integrality, ideals), not a signature. Not done: Rademacher invariants with characters on Γ<sub>0</sub>(*N*).

## Agent PR: a pre-registered test beyond *m* = 34 refutes the braid criterion

[`PR/`](PR/REPORT.md) (report in French). The criterion C1 of agent B3 ("cyclotomic part of Θ exactly Φ<sub>2</sub><sup>2</sup>Φ<sub>4</sub><sup>2</sup> with a non-cyclotomic rest" ⇒ sterile) was found after the fact on *m* ≤ 34, so it was tested on new classes, with the predictions written down first.

- **Classes** (**computed**, exact): from *m* = 35 to 50, 2,228 classes, of which 137 pass the two conditions and have an odd word sum. The code first reproduces B3's list on *m* ≤ 34.
- **Predictions frozen before any search**: [`PREDICTIONS.md`](PR/PREDICTIONS.md), sha256 `49d994c8…c6d3a535`. The file was also published by accident in commit c7dc11a, before the later search stages, with the same hash.
- **Result: C1 is refuted** (**computed**, each coincidence checked exactly as Laurent polynomials, 134 of 134): the only two surviving classes that satisfy C1, (1,1,1,2,1,7,4,1,3) and its mirror (1,1,1,3,1,4,7,1,2) for *m* = 44, are fertile (knot 1759/(−715) and fraction 759/1759; mirror 1759/(−679)). Predicted fertile: 132 confirmed, 3 without a coincidence up to *N* = 30,000.
- **New candidate twins** (**computed** within these bounds; sterility is a **conjecture**): (1,2,11,13,2) and its mirror for *m* = 35, of the same shape as the twins of *m* = 28, and (1,1,5)<sup>3</sup> for *m* = 42. The other local tests and the far search have not been run on them yet.
- The criterion C2 (odd harmonics, agent TP) was not tested: too costly.
