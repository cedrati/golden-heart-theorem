<p align="center"><b><a href="THEOREM.md">The theorem</a></b> (<a href="THEOREM.pdf">PDF</a>) · <b><a href="lean/README.md">Lean</a></b> · <b><a href="PRIOR-WORK.md">Prior work</a></b> · <b><a href="research/README.md">Notes</a></b> · <b><a href="README.fr.md">Français</a></b></p>

# The Golden Heart Theorem

*Quantum fractional translations, and coincidences between Jones polynomials and q-deformed rationals.*
Olivier Cedrati and Claude (Anthropic), December 2026.

<p align="center"><img src="figures/formulas/9a3d152f23.svg" width="164" alt="J(A)=u^{-1}\,\Sigma(B)"></p>

**In one sentence.** A rational knot has a polynomial (Jones), a fraction has another one (its quantum denominator). One theorem, checked by Lean, builds infinite families where the two are the same, and the golden ratio is its simplest case. A second theorem says that this is general: **every** such coincidence starts an infinite family.

<p align="center"><img src="figures/heart.svg" alt="A heart in the middle holds the central pattern: x+2, 1, x for the knot and x, x+4 for the fraction. The left flank is 2, 1 and the right flank is 3, on both rows. Below, an example: the Jones polynomial of the knot 89/(-32) and the quantum denominator of 35/89 have the same coefficients." width="860"></p>

| | |
| --- | --- |
| **The theorem** | [Statement and proof](THEOREM.md), [**checked by Lean**](lean/README.md) |
| **The golden case** | For <i>p</i> = 1, the theorem gives **every** golden coincidence, and Lean checks it |
| **The key object** | A matrix Λ that acts like a step of (<i>p</i> − 2)/<i>p</i>, where the group only has whole steps |
| **Reviews** | By AI only. **No human has reviewed it yet** |
| **Novelty** | The criterion of §4 below is close to known results (Kanenobu, 1989). We did not find the main theorem in a [limited search](PRIOR-WORK.md). This does not prove that it is new |
| **Not checked by Lean** | That our matrix expression is the Jones polynomial: this is a theorem of Lawrence and Rosenstein, which we quote |

## 1. The heart

Write a knot and a fraction as continued fractions. In many coincidences, the same **heart** appears, with a free number <i>x</i>:

- on the knot side: […, <i>x</i> + <i>p</i> − 1, 1, <i>x</i>, …]
- on the fraction side: […, <i>x</i>, <i>x</i> + <i>p</i> + 1, …]

Around it are two **flanks**, the same on both sides. The heart never changes. The question is: **which flanks are allowed?** The theorem gives an infinite answer: a pair of flanks works as soon as a matrix Λ sends one to the other.

**Example, <i>p</i> = 3, <i>x</i> = 1.** [2,1,<b>3,1,1</b>,3] = 89/32 and [2,1,<b>1,5</b>,3] = 89/35. The coefficients are 1,3,6,9,12,14,14,12,9,5,3,1 on both sides.

## 2. Why: a step that the group does not have

<p align="center"><img src="figures/shift.svg" alt="Top: the matrix T moves by whole steps, 0 to 1 to 2. Bottom: the matrix Lambda, for p = 3, moves 1/3 to 2/3 and 4/3 to 5/3." width="860"></p>

The modular group moves the line by whole steps, <i>z</i> ↦ <i>z</i> + 1. The matrix Λ is a quantum version of <i>z</i> ↦ <i>z</i> + (<i>p</i> − 2)/<i>p</i>, which is not in the group when <i>p</i> ≥ 3. It does not respect the whole group, only a part of it: it carries one subgroup onto another. Every element of this subgroup then gives a coincidence.

## 3. How the good flanks are built

<p align="center"><img src="figures/flanks.svg" alt="A tree for p = 3. It starts from 1/0 and uses only multiples of 3: 3/1, 6/1, 9/1, then 8/3 = 3 - 1/3 and 10/3 = 3 + 1/3. The numerators of the flanks are 3, 9, 18, 27, 24, 30. The fraction 5/3 is not allowed." width="860"></p>

Both flanks have the same numerator <i>pM</i>. The denominator is <i>M</i> + <i>e</i> on the right. On the left, read in the opposite direction, it is <i>pM</i> − (<i>M</i> − <i>e</i>): the same number <i>e</i>, with the opposite sign. The flanks are allowed when <i>M</i>/<i>e</i> is built **only with multiples of <i>p</i>**, as a signed continued fraction. We first found this rule in a table of examples; it is the same condition as the one given by Λ ([details and status](THEOREM.md#5-the-rule-on-continued-fractions)).

## 4. Where the golden ratio sits

<p align="center"><img src="figures/map.svg" alt="Three boxes. p = 1: whole step, trivial knot, the golden ratio. p = 2: no step, Hopf link. p at least 3: fractional step, torus link T(2,p), families F1 to F9 and more." width="860"></p>

For <i>p</i> = 1 the step is −1, a whole number, and Λ is just the matrix <i>T</i><sup>−1</sup>. The theorem then gives the [golden theorem](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.md): the coincidences where <i>a</i><sup>2</sup> + <i>a</i> ≡ 1 (mod <i>s</i>), the equation of the golden ratio. **It gives all of them.**

**When does such a matrix exist?** For two fractions <i>c</i> and <i>c</i>′ with the same denominator, a matrix like Λ exists exactly when <i>JJ̄</i> is the same for the two knots, where <i>J̄</i> is the polynomial of the mirror image. Jones twins, such as the [943 pair](https://github.com/cedrati/jones-rational-coincidences), satisfy this: their matrix acts like a step of 23/943 = 1/41.

## 5. What is proved, and what is not

| Statement | Status |
| --- | --- |
| The Golden Heart Theorem, for every integer <i>p</i> and every pair of flanks built from the two starting points | **Checked by Lean** |
| The remainder is the Jones polynomial of the torus link <i>T</i>(2,<i>p</i>), up to a unit and mirror image | The formula is **checked by Lean**; reading it as a torus link is classical |
| <i>p</i> = 1 gives every golden coincidence | **Checked by Lean** |
| A matrix like Λ exists if and only if <i>JJ̄</i> is the same | **Checked by Lean** |
| If the Jones polynomial of <i>s</i>/(−<i>a</i>) is the quantum denominator of <i>b</i>/<i>s</i>, up to a unit, then <i>a</i> + <i>a</i><sup>∗</sup> ≡ <i>b</i> − <i>b</i><sup>∗</sup> (mod <i>s</i>) | **Checked by Lean** |
| The rule with multiples of <i>p</i> | Equivalence of the two groups **proved** on paper; reading of the flanks **computed**, no exception in 27,737 pairs |
| **Every** coincidence between a knot and a fraction, of denominator above 2, starts an infinite family, carried by a matrix that acts as a rational translation | **Checked by Lean**, for every denominator ([proof](THEOREM.md#8-every-coincidence-starts-an-infinite-family)). This was our conjecture |
| There are no other flanks for this heart | **Conjectured**; computed up to denominator 3,000 |
| Coincidences with <i>s</i> &lt; 30,000 and <i>a</i> − <i>b</i> = <i>p</i> between 3 and 9: there are 741. The theorem gives 516 of them, which are all those with a torus remainder. A second heart, with the same Λ, gives 71 more | **Computed**; both constructions are **checked by Lean**. The 154 others come from six more hearts of the same kind, whose families are **checked by Lean** too, so **none is left unexplained** in this range |
| Below <i>s</i> = 3,000: all 518 classes with a torus remainder are explained; the 249 others all start from another heart with its own infinite family | **Computed**; the infinite family of each one is **checked by Lean** |
| The census of the classes that give the first coincidences, for <i>a</i> − <i>b</i> from 1 to 34: 1,309 classes, 1,307 decided (166 fertile, 1,141 sterile) | Each coincidence **computed** exactly; the sterility certificates **checked by Lean** ([§9](THEOREM.md)) |
| **Parity**: if the sum of the word of a class is even, the class gives no coincidence (571 classes at once) | **Checked by Lean** (`E2Bridge.lean`, `d2_odd`) |
| Our quantum vectors are the <i>q</i>-rationals of Morier-Genoud and Ovsienko, and the matrix <i>E</i> acts as the mirror <i>u</i> ↔ <i>u</i><sup>−1</sup> | **Checked by Lean** (`QRational.lean`, `Mirror.lean`) |
| The two open classes (1,9,11,2,2) and (1,2,2,11,9): no coincidence with determinant up to 10<sup>11</sup> (516,767,887 candidates each) | **Computed**; the completeness of the search is a written proof. **Open** beyond |

## 6. Read more

- [**THEOREM.md**](THEOREM.md): the statement, the proof, the golden case, the criterion, the open questions, and a [synthesis](THEOREM.md#10-synthesis-and-what-we-deduce-from-it).
- [**lean/**](lean/README.md): the Lean files, what they say and what they do not say. Start with [`Statements.lean`](lean/Statements.lean), which restates the definitions and the main statements for review.
- [**PRIOR-WORK.md**](PRIOR-WORK.md): what was already known, and who to read.
- [**research/**](research/README.md): the working notes and programs, with the negative results (in French).
- [**jones-rational-coincidences**](https://github.com/cedrati/jones-rational-coincidences): where this started, with the pair 943.

**How it was found.** Olivier Cedrati directed the work and brought back the pattern of the heart when the search was drifting to larger computations. Claude did the computations, the proofs and the Lean files. ChatGPT read the results and raised objections, several of which changed the work.

**Found a mistake?** Please open an issue, in English or French. **Contact:** [olivier@cedrati.fr](mailto:olivier@cedrati.fr)

**Licence:** [Apache 2.0](LICENSE) for the code, [CC BY 4.0](LICENSE-TEXT.md) for the text and figures.
