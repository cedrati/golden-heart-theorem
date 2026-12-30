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

## 6. The open question: the twins

**Where it comes from.** Every coincidence has a "DNA": an integer matrix <i>h</i>, read as a word of positive numbers such as (1,9,11,2,2). It depends only on the difference <i>m</i> = <i>a</i> − <i>b</i> between the two knots and the fraction. For each <i>m</i> there are finitely many classes of DNA. A class is **fertile** if it gives coincidences, and then infinitely many by §8 of the theorem; it is **sterile** if it gives none.

**The census.** For <i>m</i> from 1 to 34 there are 1,309 classes. 166 are fertile, each with an exact example (**computed**). 1,141 are sterile, each with a certificate (**checked by Lean**). **Two are left**, both with <i>m</i> = 28: (1,9,11,2,2) and its mirror image (1,2,2,11,9). We call them **the twins**. They pass every test that fertile classes pass, and yet no coincidence has ever been found for them.

**One number decides.** For each candidate <i>c</i> of a class, the computation gives one integer <i>d</i><sub>2</sub>(<i>c</i>). A coincidence needs <i>d</i><sub>2</sub>(<i>c</i>) = 0. So the question becomes: **is <i>d</i><sub>2</sub>(<i>c</i>) ever zero for the twins?** For the 43,578 candidates with denominator up to 1,000, the answer is no, and the smallest value is ±1680 (**computed**).

<p align="center"><img src="figures/twins_farey.svg" alt="The Farey tessellation between -0.7 and 1.4, with the fractions coloured by parity (odd/odd, odd/even, even/odd). A large gold arc, the axis of E, goes from -0.403 to 1.110. E mod 2 keeps all three colours." width="860"></p>

**What we know, layer by layer.** 28 = 2<sup>2</sup>·7, and each factor gives a law.

| Layer | What it says | Status |
| --- | --- | --- |
| **2: parity** | Colour each fraction by the parity of its numerator and denominator. If the DNA swaps two colours, the class is sterile: 571 classes at once. The twins keep all three colours, so parity says nothing about them | **Checked by Lean** |
| **7: the mod-7 law** | For the twins, <i>d</i><sub>2</sub> <i>n</i> ≡ 2 − 4<i>n</i><sup>2</sup> (mod 7), where <i>n</i> is the determinant of the knots. So a zero is only possible when <i>n</i> ≡ ±2 (mod 7) | **Checked by Lean** |
| **Mirror** | The two twins have the same values of <i>d</i><sub>2</sub>, up to sign, so they are fertile or sterile together. Inside one twin, the matrix <i>E</i> sends <i>d</i><sub>2</sub> to −<i>d</i><sub>2</sub> | Between the twins: **written proof**. Inside one twin: **checked by Lean** |
| **The far search** | No coincidence for <i>n</i> up to 10<sup>11</sup>: 516,767,887 candidates for each twin | **Computed**; that the search misses nothing is a written proof |
| **Modular forms** | Along the symmetries that keep the candidates, <i>d</i><sub>2</sub> changes by a correction that comes only from an Eisenstein series, with no cusp-form part. This reduces the question to **one orbit** of candidates, that of (−5,17), and one equation. The correction is the same for fertile classes, so it cannot tell them apart | **Computed** (Eisenstein); the reduction is a written proof |
| **Near misses** | An infinite sequence of candidates where <i>d</i><sub>2</sub> = ±1680, and two infinite families where <i>d</i><sub>2</sub> is at least 1680 in absolute value: on these infinite sets, no zero | **Checked by Lean** (`GapFamilies.lean`) |
| **Braids** | Our representation is the Burau representation of the braid group on 3 strands, at <i>t</i> = −<i>u</i><sup>2</sup>; <i>K</i><sub>0</sub> is a mirror. Nothing in braid terms separates the twins from the fertile classes | Burau: **checked by Lean** (`Burau.lean`); the rest: written proofs and computations |

<p align="center"><img src="figures/twins_status.svg" alt="Status of the twins. Lean: if n is not congruent to plus or minus 2 mod 7, no coincidence; double zero and mirror. Computed: no coincidence up to 10 to the 11; |d2| at least 1680 up to denominator 1000. Written proof: no other symmetry. Open: n congruent to plus or minus 2 mod 7 and n beyond 10 to the 11." width="860"></p>

**What is left.** Only the candidates with <i>n</i> ≡ ±2 (mod 7) and <i>n</i> &gt; 10<sup>11</sup>. Local arguments (modulo 2, modulo 7, the class groups) cannot finish the job: they give the same answer for the twins as for some fertile classes (**written proof**). So if the twins are sterile, the reason is global. In the zeros we know, a zero of <i>d</i><sub>2</sub> is never an accident: it always comes with a real coincidence and an extra symmetry (**computed** in every fertile class tested). This is why we think the twins are sterile, but it is a **conjecture**.

**The question, in one line.** For the class (1,9,11,2,2), prove that <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 for every admissible <i>c</i>, for example that |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680. It is a question about sums of Dedekind type, and the details are in [§9 and §10 of the theorem](THEOREM.md#10-synthesis-and-what-we-deduce-from-it) and in the [agents' notes](research/11-parallel-agents/README.md). Any idea is welcome in an issue.

## 7. Questions about the question

Behind the twins there are questions of another kind. Is there a hidden global reason, invisible to every local test? Is their sterility a rigid fact or a fact true by chance? Could it even be unprovable? Can tools from physics, where the Jones polynomial and Farey sums also appear, help? And can a collaboration between a person and AI systems produce results that hold up under human review? These questions are not results; they are asked and explained on [**a page of their own**](QUESTIONS.md).

## 8. Read more

- [**THEOREM.md**](THEOREM.md): the statement, the proof, the golden case, the criterion, the open questions, and a [synthesis](THEOREM.md#10-synthesis-and-what-we-deduce-from-it).
- [**lean/**](lean/README.md): the Lean files, what they say and what they do not say. Start with [`Statements.lean`](lean/Statements.lean), which restates the definitions and the main statements for review.
- [**PRIOR-WORK.md**](PRIOR-WORK.md): what was already known, and who to read.
- [**research/**](research/README.md): the working notes and programs, with the negative results (in French).
- [**jones-rational-coincidences**](https://github.com/cedrati/jones-rational-coincidences): where this started, with the pair 943.

**How it was found.** Olivier Cedrati directed the work and brought back the pattern of the heart when the search was drifting to larger computations. Claude did the computations, the proofs and the Lean files. ChatGPT read the results and raised objections, several of which changed the work.

**Found a mistake?** Please open an issue, in English or French. **Contact:** [olivier@cedrati.fr](mailto:olivier@cedrati.fr)

**Licence:** [Apache 2.0](LICENSE) for the code, [CC BY 4.0](LICENSE-TEXT.md) for the text and figures.
