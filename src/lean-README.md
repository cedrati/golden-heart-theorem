# What Lean checks

Thirty-three files, compiled from an empty folder with Lean 4.37.0 and Mathlib. No `sorry`, no `native_decide`; the axioms are `propext`, `Classical.choice` and `Quot.sound` only. Output, versions and SHA-256 are in [`compilation.log`](compilation.log). The comments in the files are in French.

## The new files

| File | Main statements |
| --- | --- |
| [`Heart.lean`](Heart.lean) | **The theorem.** `Adm` (the allowed pairs), `core_matrix` (the matrix $\Lambda$), `til_K0` (the twist), `Lam_T` and `Lam_P` (the intertwining), `adm_lam`, `core_laurent` ($J(A)=u^{-1}\Sigma(B)$ and the remainder), `core_any` (for any words with the same matrices) |
| [`HeartExtras.lean`](HeartExtras.lean) | `defect_J` (the remainder is $J(L^p)$ or $`u^{-1}J(L^{-p})`$), `Lam_one` ($\Lambda=\rho(T^{-1})$ for $p=1$), `golden_core`, `core_vec_gen` (any heart) |
| [`GoldenAll.lean`](GoldenAll.lean) | `golden_all`: every golden matrix comes from the construction with $p=1$, and the fraction is $(a-1)/s$ |
| [`Seed.lean`](Seed.lean) | The general form, for any starting point: `seed_vec`, `seed_adm`, `seed_laurent`. Two examples: `two_laurent` (another starting point where $\Lambda$ is a number, so any $g$ works) and `six_laurent` (the second heart, with $\Lambda$ of $p=3$ times the polynomial of the Hopf link) |
| [`LambdaCriterion.lean`](LambdaCriterion.lean) | `criterion`, `necessary`, `trace_TP` (the trace is $2-J\bar J$), `jbar_eq` ($\bar J$ is $J$ with $u$ and $u^{-1}$ exchanged), `nonzero` (so $\Lambda$ is invertible) |
| [`Germination.lean`](Germination.lean) | **The second theorem.** `every_coincidence`: every coincidence of denominator above 2 starts an infinite family (`every_coincidence_unit` for an equality up to a unit). Steps: `X_corner`, `flip_rep`, `intertwiner`, `germ`, `all_pairs`, `den_formula` |
| [`Palindrome.lean`](Palindrome.lean) | `palindrome`: for every coincidence, $-\delta^2-\mathrm{tr}(\rho(h)K_0)$ is a Laurent polynomial times its mirror, with value $a-b$ at $u=1$. A necessary condition for the first seeds |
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
