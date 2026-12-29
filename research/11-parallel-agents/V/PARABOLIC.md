# The parabolic law, proved (main session)

Notation: *f* = (*e*, *N*) for *c* = *e*/*N*, *A* = *E* − *I*, *f*′ = *Af*/*m* (the partner), *c*<sub>0</sub> admissible with vector *f*<sub>0</sub>, *t* = det(*f*, *f*<sub>0</sub>), *P* the parabolic matrix *g*<sub>0</sub>*T g*<sub>0</sub><sup>−1</sup> fixing *c*<sub>0</sub>, *P*′ the one fixing *c*<sub>0</sub>′. Write *u* = 1 + ε.

**Statement.** For every admissible *c* and every *k* ∈ ℤ,

*d*<sub>2</sub>(*P*<sup>*k*</sup>*c*) = *d*<sub>2</sub>(*c*) + *d*<sub>2</sub>(*c*<sub>0</sub>) *k*²*t*² + *k* σ(*c*, *c*<sub>0</sub>),

with σ independent of *k* (up to the sign of each *d*<sub>2</sub>, which depends on the choice of words). This is the law found by agent O, with β = σ/(*t d*<sub>2</sub>(*c*<sub>0</sub>)) when *d*<sub>2</sub>(*c*<sub>0</sub>) ≠ 0.

**Step 1, exact (checked by Lean, `lean/Mirror.lean`, `parabolic_D`).** For all words and every *u* with *u* − *u*<sup>−1</sup> ≠ 0,

*D*(*P*<sup>*k*</sup>*c*, *P*′<sup>*k*</sup>*c*′) = *u*<sup>−2*k*</sup>*D*<sub>*c*</sub> + *u*<sup>−*k*</sup>(α′ *C*<sub>1</sub> + α *C*<sub>2</sub>) + αα′ *D*<sub>*c*<sub>0</sub></sub>,

where *C*<sub>1</sub> = det(*Mv*<sub>*c*</sub>, *v*<sub>*c*<sub>0</sub>′</sub>), *C*<sub>2</sub> = det(*Mv*<sub>*c*<sub>0</sub></sub>, *v*<sub>*c*′</sub>), and α = (*u*<sup>*k*</sup> − *u*<sup>−*k*</sup>) *x*<sub>1</sub> + [*k*] *x*<sub>2</sub> with *x*<sub>2</sub> = det(*v*<sub>*c*<sub>0</sub></sub>, *v*<sub>*c*</sub>) (α′ the same with primes). It comes from ρ(*g*<sub>0</sub>*T*<sup>*k*</sup>*g*<sub>0</sub><sup>−1</sup>)*v* = *u*<sup>−*k*</sup>*v* + α(*v*) *v*<sub>*c*<sub>0</sub></sub> (`rep_par`).

**Step 2, the partner (written proof, agent O).** The partner of *P*<sup>*k*</sup>*c* is *P*′<sup>*k*</sup>*c*′: *A*(*f* + *k t f*<sub>0</sub>)/*m* = *f*′ + *k t f*<sub>0</sub>′, and det(*f*′, *f*<sub>0</sub>′) = det(*A*) det(*f*, *f*<sub>0</sub>)/*m*² = *t*, because det *A* = det *E* − tr *E* + 1 = *m*².

**Step 3, expansion at *u* = 1 (written proof).** At *u* = 1, *M* = *A* (since *K*<sub>0</sub>(1) = *W*), so *C*<sub>1</sub>(1) = *m t* and *C*<sub>2</sub>(1) = −*m t*, while *x*<sub>2</sub>(1) = *x*<sub>2</sub>′(1) = −*t*. Hence *S* = α′*C*<sub>1</sub> + α*C*<sub>2</sub> vanishes at *u* = 1. Its ε-coefficient is *k* σ<sub>1</sub> with σ<sub>1</sub> independent of *k*, because *u*<sup>*k*</sup> − *u*<sup>−*k*</sup> = 2*k*ε − *k*ε² + O(ε³) and [*k*] = *k* + γ<sub>*k*</sub>ε² + O(ε³). Its ε²-coefficient is *k* σ<sub>2</sub> + γ<sub>*k*</sub>(*x*<sub>2</sub>′(1)*C*<sub>1</sub>(1) + *x*<sub>2</sub>(1)*C*<sub>2</sub>(1)) = *k* σ<sub>2</sub>, the cubic term γ<sub>*k*</sub> cancelling for the same reason. *D*<sub>*c*</sub> and *D*<sub>*c*<sub>0</sub></sub> vanish to order 2 (agent C, fact 2, written proof). So:

- the ε-coefficient of *D*(*P*<sup>*k*</sup>*c*, …) is *k* σ<sub>1</sub>; it is 0 because *P*<sup>*k*</sup>*c* is admissible (fact 2 again), so σ<sub>1</sub> = 0;
- the ε²-coefficient is *d*<sub>2</sub>(*c*) + (*k* σ<sub>2</sub> − *k*²σ<sub>1</sub>) + α(1)α′(1) *d*<sub>2</sub>(*c*<sub>0</sub>) = *d*<sub>2</sub>(*c*) + *k* σ<sub>2</sub> + *k*²*t*² *d*<sub>2</sub>(*c*<sub>0</sub>).

This is the law, with σ = σ<sub>2</sub>. A change of words multiplies *D* by ±*u*<sup>*j*</sup>, which changes *d*<sub>2</sub> at most by its sign.

**What is still only computed:** that β is linear in *f* (β = det(*f*, *w*<sub>0</sub>)/14), and that *P* is an exact symmetry when *d*<sub>2</sub>(*c*<sub>0</sub>) = 0 (σ = 0 then). Steps 2 and 3 are written proofs, not Lean.
