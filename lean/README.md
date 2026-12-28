# What Lean checks

Thirty-three files, compiled from an empty folder with Lean 4.37.0 and Mathlib. No `sorry`, no `native_decide`; the axioms are `propext`, `Classical.choice` and `Quot.sound` only. Output, versions and SHA-256 are in [`compilation.log`](compilation.log). The comments in the files are in French.

## The new files

| File | Main statements |
| --- | --- |
| [`Heart.lean`](Heart.lean) | **The theorem.** `Adm` (the allowed pairs), `core_matrix` (the matrix Λ), `til_K0` (the twist), `Lam_T` and `Lam_P` (the intertwining), `adm_lam`, `core_laurent` (<i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup>Σ(<i>B</i>) and the remainder), `core_any` (for any words with the same matrices) |
| [`HeartExtras.lean`](HeartExtras.lean) | `defect_J` (the remainder is <i>J</i>(<i>L</i><sup><i>p</i></sup>) or <i>u</i><sup>−1</sup><i>J</i>(<i>L</i><sup>−<i>p</i></sup>)), `Lam_one` (Λ = <i>ρ</i>(<i>T</i><sup>−1</sup>) for <i>p</i> = 1), `golden_core`, `core_vec_gen` (any heart) |
| [`GoldenAll.lean`](GoldenAll.lean) | `golden_all`: every golden matrix comes from the construction with <i>p</i> = 1, and the fraction is (<i>a</i> − 1)/<i>s</i> |
| [`Seed.lean`](Seed.lean) | The general form, for any starting point: `seed_vec`, `seed_adm`, `seed_laurent`. Two examples: `two_laurent` (another starting point where Λ is a number, so any <i>g</i> works) and `six_laurent` (the second heart, with Λ of <i>p</i> = 3 times the polynomial of the Hopf link) |
| [`LambdaCriterion.lean`](LambdaCriterion.lean) | `criterion`, `necessary`, `trace_TP` (the trace is 2 − <i>JJ̄</i>), `jbar_eq` (<i>J̄</i> is <i>J</i> with <i>u</i> and <i>u</i><sup>−1</sup> exchanged), `nonzero` (so Λ is invertible) |
| [`Germination.lean`](Germination.lean) | **The second theorem.** `every_coincidence`: every coincidence of denominator above 2 starts an infinite family (`every_coincidence_unit` for an equality up to a unit). Steps: `X_corner`, `flip_rep`, `intertwiner`, `germ`, `all_pairs`, `den_formula` |
| [`Palindrome.lean`](Palindrome.lean) | `palindrome`: for every coincidence, −<i>δ</i><sup>2</sup> − tr(<i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub>) is a Laurent polynomial times its mirror, with value <i>a</i> − <i>b</i> at <i>u</i> = 1. A necessary condition for the first seeds |
| [`Census.lean`](Census.lean) | A small program that checks one coincidence and its two parabolics, and the proof that it is correct: `family_of_good`. To go fast, it stores each polynomial in one large integer, its value at 2<sup>256</sup>. `goodP_of_fast` proves that this is safe, because the coefficients are bounded. `HasFamily s a b` says that the coincidence (<i>s</i>,<i>a</i>,<i>b</i>) is the first term of an infinite family, with growing denominators |
| [`EveryFamily.lean`](EveryFamily.lean) | `table3000_families` (767 coincidences) and `table30000_families` (741): **each one starts an infinite family**. The data are in `Below3000_1` to `4` and `Below30000_1` to `4` |
| [`NewHearts.lean`](NewHearts.lean) | Six more hearts (steps 2/3, 1/2, 6/7, 3/4, 8/9, 5/9), with one intertwined cusp each: `h67_laurent` and the others |
| [`Congruence.lean`](Congruence.lean) | `js_congruence`: <i>s</i> divides (<i>a</i> − <i>b</i>)<i>ab</i> + <i>a</i> + <i>b</i> |

## The files that come from [jones-rational-coincidences](https://github.com/cedrati/jones-rational-coincidences)

They are identical copies. [`Golden.lean`](Golden.lean), [`Doree.lean`](Doree.lean) and [`Twisted.lean`](Twisted.lean) contain the golden theorem; [`Presentation.lean`](Presentation.lean) proves that <i>ρ</i> depends only on the matrix; [`F3.lean`](F3.lean) and [`Mech.lean`](Mech.lean) contain the families F1 to F5, proved before the theorem; [`NoteA.lean`](NoteA.lean) is a rule for twin knots; [`Paper.lean`](Paper.lean) matches our formula with the one of Lawrence and Rosenstein. The others are their dependencies.

## The dictionary

| In the notes | In Lean |
| --- | --- |
| <i>J</i>(<i>γ</i>), Σ(<i>γ</i>) | `J w`, `Sig w`, for a word `w` in `wS` and `wT` |
| <i>ρ</i>(<i>γ</i>), and the integer matrix <i>γ</i> | `rep uL w`, `m w` |
| <i>g̃</i> | `tilW g` |
| <i>L</i><sup><i>p</i></sup>, <i>P</i>, <i>P</i>′ | `wL p`, `wP p`, `wP' p` |
| <i>A</i>, <i>B</i> | `wA p g g'`, `wB p g g'` |
| Λ, <i>K</i><sub>0</sub> | `Lam u X` with `X = u ^ p`, `K0 u` |

## What Lean does not say

- That <i>J</i> is the Jones polynomial of the knot, up to a unit. This is Theorem 4.2 of Lawrence and Rosenstein; `Paper.lean` only matches the formulas.
- That the remainder is the polynomial of a torus link. Lean gives the formula; the reading is classical.
- That the allowed pairs are the only ones. This is a conjecture.
- That the two lists of `EveryFamily.lean` are complete. This is computed.
- The rule on continued fractions, and the counts of coincidences. They are computed.

## To run it

```bash
cd lean && lake exe cache get && lake build
```
