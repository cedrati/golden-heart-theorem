# What Lean checks

Forty-six files, compiled from an empty folder with Lean 4.37.0 and Mathlib. No `sorry`, no `native_decide`; the axioms are `propext`, `Classical.choice` and `Quot.sound` only. Output, versions and SHA-256 are in [`compilation.log`](compilation.log). The comments in the files are in French.

## Start here

[`Statements.lean`](Statements.lean) restates, in plain terms, the basic definitions (<i>ρ</i>, <i>J</i>, Σ, the integer matrix, <i>M</i>, <i>D</i>) and the main statements, and Lean checks that each one is exactly the statement proved elsewhere. A reviewer can audit the project by reading this one file. What Lean does not check is said at its top: that <i>J</i> is the Jones polynomial (Lawrence–Rosenstein, Theorem 4.2) and that |<i>s</i>| is the determinant of the knot.

## The new files

| File | Main statements |
| --- | --- |
| [`Heart.lean`](Heart.lean) | **The theorem.** `Adm` (the allowed pairs), `core_matrix` (the matrix Λ), `til_K0` (the twist), `Lam_T` and `Lam_P` (the intertwining), `adm_lam`, `core_laurent` (<i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup>Σ(<i>B</i>) and the remainder), `core_any` (for any words with the same matrices) |
| [`HeartExtras.lean`](HeartExtras.lean) | `defect_J` (the remainder is <i>J</i>(<i>L</i><sup><i>p</i></sup>) or <i>u</i><sup>−1</sup><i>J</i>(<i>L</i><sup>−<i>p</i></sup>)), `Lam_one` (Λ = <i>ρ</i>(<i>T</i><sup>−1</sup>) for <i>p</i> = 1), `golden_core`, `core_vec_gen` (any heart) |
| [`GoldenAll.lean`](GoldenAll.lean) | `golden_all`: every golden matrix comes from the construction with <i>p</i> = 1, and the fraction is (<i>a</i> − 1)/<i>s</i> |
| [`Seed.lean`](Seed.lean) | The general form, for any starting point: `seed_vec`, `seed_adm`, `seed_laurent`. Two examples: `two_laurent` (another starting point where Λ is a number, so any <i>g</i> works) and `six_laurent` (the second heart, with Λ of <i>p</i> = 3 times the polynomial of the Hopf link) |
| [`LambdaCriterion.lean`](LambdaCriterion.lean) | `criterion`, `necessary`, `trace_TP` (the trace is 2 − <i>JJ̄</i>), `jbar_eq` (<i>J̄</i> is <i>J</i> with <i>u</i> and <i>u</i><sup>−1</sup> exchanged), `nonzero` (so Λ is invertible) |
| [`Germination.lean`](Germination.lean) | **The second theorem.** `every_coincidence`: every coincidence of denominator above 2 starts an infinite family (`every_coincidence_unit` for an equality up to a unit). Steps: `X_corner`, `flip_rep`, `intertwiner`, `germ`, `all_pairs`, `den_formula` |
| [`Knots.lean`](Knots.lean) | `every_coincidence_knots`: if the denominator is odd, the family contains infinitely many coincidences with an odd denominator, so infinitely many distinct rational knots (the determinant is a classical invariant) |
| [`Mirror.lean`](Mirror.lean) | `mirror_D`: replacing (<i>c</i>,<i>c</i>′) by (<i>E</i>·<i>c</i>,<i>E</i>·<i>c</i>′), with <i>E</i> = <i>hW</i>, turns det(<i>Mv</i><sub><i>c</i></sub>,<i>v</i><sub><i>c</i>′</sub>)(<i>u</i>) into minus its value at <i>u</i><sup>−1</sup>; `mirror_DL`: the same in ℤ[<i>u</i>,<i>u</i><sup>−1</sup>]; `mirror_d2`: the coefficient <i>d</i><sub>2</sub> of the double zero at <i>u</i> = 1 only changes sign; `parabolic_D`: the polynomial <i>D</i> at (<i>P</i><sup><i>k</i></sup><i>c</i>,<i>P</i>′<sup><i>k</i></sup><i>c</i>′) for the parabolic matrices fixing <i>c</i><sub>0</sub> and <i>c</i><sub>0</sub>′ |
| [`QRational.lean`](QRational.lean) | The bridge with the quantum rationals of Morier-Genoud and Ovsienko: `conj_rep` (<i>λ</i>(<i>g</i>) <i>Cρ</i><sub><i>u</i></sub>(<i>g</i>) = <i>M</i><sub><i>q</i></sub>(<i>g</i>) <i>C</i> with <i>q</i> = <i>u</i><sup>2</sup>, <i>C</i> = diag(1,<i>u</i>)), `vec_rep` and `det_zero` ([<i>g</i>·∞]<sub><i>q</i></sub> = <i>v</i><sub>0</sub>/(<i>uv</i><sub>1</sub>) for <i>v</i> = <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub>) |
| [`E2Parity.lean`](E2Parity.lean), [`E2Bridge.lean`](E2Bridge.lean) | **Parity.** `d2_odd`: if <i>E</i> = <i>m</i>(<i>h</i>)<i>W</i> is an involution mod 2 (the case of an even word sum), tr <i>E</i> = −<i>m</i><sup>2</sup> and <i>c</i>′ is the partner of <i>c</i>, then <i>d</i><sub>2</sub> is odd, so never zero. `d2_even`: otherwise <i>d</i><sub>2</sub> is even. Steps: `rep_phi` (the reduction of <i>ρ</i> mod (2,(<i>u</i> − 1)<sup>3</sup>) depends only on the matrix mod 4), `core` (a finite check by the kernel) |
| [`DoubleZero.lean`](DoubleZero.lean) | **The double zero.** `DL_double`: for every partner pair (tr <i>E</i> = −<i>m</i><sup>2</sup>, (<i>E</i> − 1)<i>v</i><sub><i>c</i></sub> = <i>m</i> <i>v</i><sub><i>c</i>′</sub>), <i>D</i> is divisible by (<i>u</i> − 1)<sup>2</sup>; `DL_double_mirror`: the same with the mirror, so <i>d</i><sub>2</sub>(<i>E</i>·<i>c</i>) = −<i>d</i><sub>2</sub>(<i>c</i>) without hypothesis |
| [`L7Mod7.lean`](L7Mod7.lean) | **The mod-7 law of the open class** (1,9,11,2,2). `d2_mod7`: <i>d</i><sub>2</sub> <i>n</i> ≡ 2 − 4<i>n</i><sup>2</sup> (mod 7) with <i>n</i> = det(<i>f</i>′,<i>f</i>); `d2_ne_zero_of_mod7`: if <i>n</i> is not ±2 mod 7, then <i>d</i><sub>2</sub> ≠ 0; `level_mod7`: if <i>d</i><sub>2</sub> = 240<i>k</i>, then <i>k</i> ≡ <i>n</i><sup>−1</sup> − 2<i>n</i>. Steps: `first_order` (the first-order deformation is an exact coboundary), `core7` (1,764 cases decided by the kernel) |
| [`Burau.lean`](Burau.lean) | **The braid group.** `burau_T`, `burau_STS`: <i>ρ</i> is the reduced Burau representation of <i>B</i><sub>3</sub> at <i>t</i> = −<i>u</i><sup>2</sup>, with σ₁ ↦ T and σ₂ ↦ STS⁻¹, up to the scalar <i>u</i><sup>−1</sup> and <i>D</i> = diag(1,<i>u</i><sup>−1</sup>); `psi_braid`, `rho_braid`: the braid relation; `rho_Delta`: the Garside element goes to <i>ρ</i>(<i>S</i>)<sup>−1</sup>; `K0_sq`: <i>K</i><sub>0</sub><sup>2</sup> = (<i>u</i><sup>2</sup> − 1 + <i>u</i><sup>−2</sup>) <i>I</i> |
| [`GapFamilies.lean`](GapFamilies.lean) | **Near misses of the open class** (1,9,11,2,2) (agent GAP). `d2_invariant`: for two fixed words <i>a</i>,<i>a</i>′ and **all** words <i>g</i>,<i>g</i>′, <i>d</i><sub>2</sub>(<i>ag</i>,<i>a</i>′<i>g</i>′) = <i>d</i><sub>2</sub>(<i>g</i>,<i>g</i>′) (the form det(<i>Mv</i>,<i>w</i>) is invariant modulo (<i>u</i> − 1)<sup>3</sup>); `near_miss_even`, `near_miss_odd`: for every <i>i</i>, the points <i>x</i><sub><i>j</i></sub> = [−8;1,6,2,(1,1,2,1,2,2)<sup><i>j</i></sup>] are admissible with <i>d</i><sub>2</sub> = ±1680 (`point_even`, `point_odd`, `gz_pow`); `family_13a`, `family_13b`, `family_16a`, `family_16b`: on the infinite families [−8;1,3,<i>t</i>] and [−8;1,6,<i>t</i>], <i>d</i><sub>2</sub> is an explicit cubic in <i>t</i>, |<i>d</i><sub>2</sub>| ≥ 1680, and no level from 2 to 8 times 1680 occurs. The statements are about explicit words; that another word for the same point gives the same <i>d</i><sub>2</sub> is not formalised |
| [`Statements.lean`](Statements.lean) | The definitions and main statements, written out for review (see above) |
| [`Palindrome.lean`](Palindrome.lean) | `palindrome`: for every coincidence, −<i>δ</i><sup>2</sup> − tr(<i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub>) is a Laurent polynomial times its mirror, with value <i>a</i> − <i>b</i> at <i>u</i> = 1. A necessary condition for the first seeds |
| [`Seeds.lean`](Seeds.lean) | `two_conditions`: the condition of `Palindrome.lean`, and the second one, on the ideal generated by the entries of <i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub> − <i>I</i> |
| [`Sterile.lean`](Sterile.lean) | Two ways to exclude a class: `sterile_norm` (a value that is not a norm, for instance a negative value on the unit circle) and `sterile_zero` (a zero of the determinant where the matrix does not vanish). The evaluations for each class are computed outside Lean |
| [`Converse.lean`](Converse.lean) | `dna_iff`: a DNA <i>h</i> gives a coincidence if and only if <i>Me</i><sub>1</sub> is a multiple of a quantum vector <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub>. Also `corner_formula` (a coincidence is a zero corner) and `ML_conj` (the class acts by conjugation) |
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

To compile the files one by one, as for `compilation.log`, with a Mathlib already built: `bash compile.sh` (it also checks that no file uses `sorry` or `native_decide`).
