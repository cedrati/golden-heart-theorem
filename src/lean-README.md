# What Lean checks

Forty-six files, compiled from an empty folder with Lean 4.37.0 and Mathlib. No `sorry`, no `native_decide`; the axioms are `propext`, `Classical.choice` and `Quot.sound` only. Output, versions and SHA-256 are in [`compilation.log`](compilation.log). The comments in the files are in French.

## Start here

[`Statements.lean`](Statements.lean) restates, in plain terms, the basic definitions ($\rho$, $J$, $\Sigma$, the integer matrix, $M$, $D$) and the main statements, and Lean checks that each one is exactly the statement proved elsewhere. A reviewer can audit the project by reading this one file. What Lean does not check is said at its top: that $J$ is the Jones polynomial (Lawrence–Rosenstein, Theorem 4.2) and that $|s|$ is the determinant of the knot.

## The new files

| File | Main statements |
| --- | --- |
| [`Heart.lean`](Heart.lean) | **The theorem.** `Adm` (the allowed pairs), `core_matrix` (the matrix $\Lambda$), `til_K0` (the twist), `Lam_T` and `Lam_P` (the intertwining), `adm_lam`, `core_laurent` ($J(A)=u^{-1}\Sigma(B)$ and the remainder), `core_any` (for any words with the same matrices) |
| [`HeartExtras.lean`](HeartExtras.lean) | `defect_J` (the remainder is $J(L^p)$ or $`u^{-1}J(L^{-p})`$), `Lam_one` ($\Lambda=\rho(T^{-1})$ for $p=1$), `golden_core`, `core_vec_gen` (any heart) |
| [`GoldenAll.lean`](GoldenAll.lean) | `golden_all`: every golden matrix comes from the construction with $p=1$, and the fraction is $(a-1)/s$ |
| [`Seed.lean`](Seed.lean) | The general form, for any starting point: `seed_vec`, `seed_adm`, `seed_laurent`. Two examples: `two_laurent` (another starting point where $\Lambda$ is a number, so any $g$ works) and `six_laurent` (the second heart, with $\Lambda$ of $p=3$ times the polynomial of the Hopf link) |
| [`LambdaCriterion.lean`](LambdaCriterion.lean) | `criterion`, `necessary`, `trace_TP` (the trace is $2-J\bar J$), `jbar_eq` ($\bar J$ is $J$ with $u$ and $u^{-1}$ exchanged), `nonzero` (so $\Lambda$ is invertible) |
| [`Germination.lean`](Germination.lean) | **The second theorem.** `every_coincidence`: every coincidence of denominator above 2 starts an infinite family (`every_coincidence_unit` for an equality up to a unit). Steps: `X_corner`, `flip_rep`, `intertwiner`, `germ`, `all_pairs`, `den_formula` |
| [`Knots.lean`](Knots.lean) | `every_coincidence_knots`: if the denominator is odd, the family contains infinitely many coincidences with an odd denominator, so infinitely many distinct rational knots (the determinant is a classical invariant) |
| [`Mirror.lean`](Mirror.lean) | `mirror_D`: replacing $(c,c')$ by $(E\cdot c,E\cdot c')$, with $E=hW$, turns $\mathrm{det}(Mv_c,v_{c'})(u)$ into minus its value at $u^{-1}$; `mirror_DL`: the same in $\mathbb Z[u,u^{-1}]$; `mirror_d2`: the coefficient $d_2$ of the double zero at $u=1$ only changes sign; `parabolic_D`: the polynomial $D$ at $(P^kc,P'^kc')$ for the parabolic matrices fixing $c_0$ and $c_0'$ |
| [`QRational.lean`](QRational.lean) | The bridge with the quantum rationals of Morier-Genoud and Ovsienko: `conj_rep` ($\lambda(g)\,C\rho_u(g)=M_q(g)\,C$ with $q=u^2$, $C=\mathrm{diag}(1,u)$), `vec_rep` and `det_zero` ($[g\cdot\infty]_q=v_0/(uv_1)$ for $v=\rho(g)e_1$) |
| [`E2Parity.lean`](E2Parity.lean), [`E2Bridge.lean`](E2Bridge.lean) | **Parity.** `d2_odd`: if $E=m(h)W$ is an involution mod 2 (the case of an even word sum), $\mathrm{tr}\,E=-m^2$ and $c'$ is the partner of $c$, then $d_2$ is odd, so never zero. `d2_even`: otherwise $d_2$ is even. Steps: `rep_phi` (the reduction of $\rho$ mod $(2,(u-1)^3)$ depends only on the matrix mod 4), `core` (a finite check by the kernel) |
| [`DoubleZero.lean`](DoubleZero.lean) | **The double zero.** `DL_double`: for every partner pair ($\mathrm{tr}\,E=-m^2$, $(E-1)v_c=m\,v_{c'}$), $D$ is divisible by $(u-1)^2$; `DL_double_mirror`: the same with the mirror, so $d_2(E\cdot c)=-d_2(c)$ without hypothesis |
| [`L7Mod7.lean`](L7Mod7.lean) | **The mod-7 law of the open class** $(1,9,11,2,2)$. `d2_mod7`: $d_2\,n\equiv2-4n^2 \pmod 7$ with $n=\mathrm{det}(f',f)$; `d2_ne_zero_of_mod7`: if $n$ is not $\pm2$ mod 7, then $d_2\ne0$; `level_mod7`: if $d_2=240k$, then $k\equiv n^{-1}-2n$. Steps: `first_order` (the first-order deformation is an exact coboundary), `core7` (1,764 cases decided by the kernel) |
| [`Burau.lean`](Burau.lean) | **The braid group.** `burau_T`, `burau_STS`: $\rho$ is the reduced Burau representation of $B_3$ at $t=-u^2$, with σ₁ ↦ T and σ₂ ↦ STS⁻¹, up to the scalar $u^{-1}$ and $D=\mathrm{diag}(1,u^{-1})$; `psi_braid`, `rho_braid`: the braid relation; `rho_Delta`: the Garside element goes to $\rho(S)^{-1}$; `K0_sq`: $K_0^2=(u^2-1+u^{-2})\,I$ |
| [`GapFamilies.lean`](GapFamilies.lean) | **Near misses of the open class** $(1,9,11,2,2)$ (agent GAP). `d2_invariant`: for two fixed words $a,a'$ and **all** words $g,g'$, $d_2(ag,a'g')=d_2(g,g')$ (the form $\mathrm{det}(Mv,w)$ is invariant modulo $(u-1)^3$); `near_miss_even`, `near_miss_odd`: for every $i$, the points $x_j=[-8;1,6,2,(1,1,2,1,2,2)^j]$ are admissible with $d_2=\pm1680$ (`point_even`, `point_odd`, `gz_pow`); `family_13a`, `family_13b`, `family_16a`, `family_16b`: on the infinite families $[-8;1,3,t]$ and $[-8;1,6,t]$, $d_2$ is an explicit cubic in $t$, $|d_2|\ge1680$, and no level from 2 to 8 times 1680 occurs. The statements are about explicit words; that another word for the same point gives the same $d_2$ is not formalised |
| [`Statements.lean`](Statements.lean) | The definitions and main statements, written out for review (see above) |
| [`Palindrome.lean`](Palindrome.lean) | `palindrome`: for every coincidence, $-\delta^2-\mathrm{tr}(\rho(h)K_0)$ is a Laurent polynomial times its mirror, with value $a-b$ at $u=1$. A necessary condition for the first seeds |
| [`Seeds.lean`](Seeds.lean) | `two_conditions`: the condition of `Palindrome.lean`, and the second one, on the ideal generated by the entries of $\rho(h)K_0-I$ |
| [`Sterile.lean`](Sterile.lean) | Two ways to exclude a class: `sterile_norm` (a value that is not a norm, for instance a negative value on the unit circle) and `sterile_zero` (a zero of the determinant where the matrix does not vanish). The evaluations for each class are computed outside Lean |
| [`Converse.lean`](Converse.lean) | `dna_iff`: a DNA $h$ gives a coincidence if and only if $Me_1$ is a multiple of a quantum vector $\rho(g)e_1$. Also `corner_formula` (a coincidence is a zero corner) and `ML_conj` (the class acts by conjugation) |
| [`Census.lean`](Census.lean) | A small program that checks one coincidence and its two parabolics, and the proof that it is correct: `family_of_good`. To go fast, it stores each polynomial in one large integer, its value at $2^{256}$. `goodP_of_fast` proves that this is safe, because the coefficients are bounded. `HasFamily s a b` says that the coincidence $(s,a,b)$ is the first term of an infinite family, with growing denominators |
| [`EveryFamily.lean`](EveryFamily.lean) | `table3000_families` (767 coincidences) and `table30000_families` (741): **each one starts an infinite family**. The data are in `Below3000_1` to `4` and `Below30000_1` to `4` |
| [`NewHearts.lean`](NewHearts.lean) | Six more hearts (steps 2/3, 1/2, 6/7, 3/4, 8/9, 5/9), with one intertwined cusp each: `h67_laurent` and the others |
| [`Congruence.lean`](Congruence.lean) | `js_congruence`: $s$ divides $(a-b)ab+a+b$ |

## The files that come from [jones-rational-coincidences](https://github.com/cedrati/jones-rational-coincidences)

They are identical copies. [`Golden.lean`](Golden.lean), [`Doree.lean`](Doree.lean) and [`Twisted.lean`](Twisted.lean) contain the golden theorem; [`Presentation.lean`](Presentation.lean) proves that $\rho$ depends only on the matrix; [`F3.lean`](F3.lean) and [`Mech.lean`](Mech.lean) contain the families F1 to F5, proved before the theorem; [`NoteA.lean`](NoteA.lean) is a rule for twin knots; [`Paper.lean`](Paper.lean) matches our formula with the one of Lawrence and Rosenstein. The others are their dependencies.

## The dictionary

| In the notes | In Lean |
| --- | --- |
| $J(\gamma)$, $\Sigma(\gamma)$ | `J w`, `Sig w`, for a word `w` in `wS` and `wT` |
| $\rho(\gamma)$, and the integer matrix $\gamma$ | `rep uL w`, `m w` |
| $\tilde g$ | `tilW g` |
| $L^p$, $P$, $P'$ | `wL p`, `wP p`, `wP' p` |
| $A$, $B$ | `wA p g g'`, `wB p g g'` |
| $\Lambda$, $K_0$ | `Lam u X` with `X = u ^ p`, `K0 u` |

## What Lean does not say

- That $J$ is the Jones polynomial of the knot, up to a unit. This is Theorem 4.2 of Lawrence and Rosenstein; `Paper.lean` only matches the formulas.
- That the remainder is the polynomial of a torus link. Lean gives the formula; the reading is classical.
- That the allowed pairs are the only ones. This is a conjecture.
- That the two lists of `EveryFamily.lean` are complete. This is computed.
- The rule on continued fractions, and the counts of coincidences. They are computed.

## To run it

```bash
cd lean && lake exe cache get && lake build
```

To compile the files one by one, as for `compilation.log`, with a Mathlib already built: `bash compile.sh` (it also checks that no file uses `sorry` or `native_decide`).
