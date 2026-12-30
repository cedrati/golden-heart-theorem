# The Golden Heart Theorem: statement and proof

*[Version française](THEOREM.fr.md)* · *Olivier Cedrati and Claude (Anthropic), 28 December 2026.*

**Status:** the theorem of §2, the golden case (§4), the criterion (§6), the congruence (§7) and the theorem of §8 are **checked by Lean** ([files](lean/README.md)). What is only computed or conjectured is marked. Read by AI only.

## 1. The setting

**The representation.** Put <i>δ</i> = <i>u</i> − <i>u</i><sup>−1</sup> and <i>N</i><sub>6</sub> = <i>δ</i><sup>2</sup> + 1. Let <i>S</i>,<i>T</i> be the usual generators of SL<sub>2</sub>(ℤ) and

<p align="center"><img src="figures/formulas/8e145d88a7.svg" width="339" alt="\rho(S)=\begin{pmatrix}0&amp;-1\cr 1&amp;0\end{pmatrix},\quad \rho(T)=\begin{pmatrix}u&amp;1\cr 0&amp;u^{-1}\end{pmatrix}"></p>

and the two vectors

<p align="center"><img src="figures/formulas/c6acab16ba.svg" width="218" alt="e_1=\begin{pmatrix}1\cr 0\end{pmatrix},\quad w=\begin{pmatrix}1\cr -\delta\end{pmatrix}"></p>

Up to normalisation, this is the reduced Burau representation of the braid group on three strands, and the <i>q</i>-deformed modular group of Morier-Genoud and Ovsienko, with <i>q</i> = <i>u</i><sup>2</sup>.

**The two polynomials.** For <i>γ</i> in SL<sub>2</sub>(ℤ):
- Σ(<i>γ</i>) is the lower left entry of <i>ρ</i>(<i>γ</i>). If the first column of <i>γ</i> is (<i>b</i>,<i>s</i>), it is the **quantum denominator** of <i>b</i>/<i>s</i>, up to a power of <i>u</i>.
- <i>J</i>(<i>γ</i>) is the second coordinate of <i>ρ</i>(<i>γ</i>)<i>w</i>. If the first column of <i>γ</i> is (<i>a</i>,<i>s</i>), it is the **Jones polynomial** of the rational knot <i>s</i>/(−<i>a</i>), up to a unit and a change of variable (Lawrence and Rosenstein, Theorem 4.2).

**Notation.** We use <i>L</i> = <i>ST</i><sup>−1</sup><i>S</i><sup>−1</sup> and a matrix <i>K</i><sub>0</sub>:

<p align="center"><img src="figures/formulas/5b2de8a8b9.svg" width="280" alt="L=\begin{pmatrix}1&amp;0\cr 1&amp;1\end{pmatrix},\quad K_0=\begin{pmatrix}\delta&amp;1\cr 1&amp;-\delta\end{pmatrix}"></p>

For a matrix <i>g</i>, <i>g̃</i> is <i>g</i> with its two rows exchanged and its two columns exchanged. So <i>T̃</i> = <i>L</i>.

## 2. The theorem

Fix an integer <i>p</i>. Put <i>R</i> = <i>TL</i><sup>−<i>p</i></sup> and

<p align="center"><img src="figures/formulas/2b82f9ccfe.svg" width="272" alt="P=L^p\thinspace T\thinspace L^{-p},\quad P'=R\thinspace T\thinspace R^{-1}"></p>

These are two copies of <i>T</i>, centred at 1/<i>p</i> and at (<i>p</i> − 1)/<i>p</i>.

**Allowed pairs.** They are the pairs (<i>g</i>,<i>g</i>′) obtained from the two starting pairs
- (1,1) (first type),
- (<i>L</i><sup><i>p</i></sup>, <i>R</i>) (second type),

by three moves:

<p align="center"><img src="figures/formulas/2ba1c3e4b4.svg" width="225" alt="\begin{aligned} (g,\ g')&amp;\to(T^{\pm1}g,\ T^{\pm1}g')\cr (g,\ g')&amp;\to(P^{\pm1}g,\ P'^{\pm1}g')\cr (g,\ g')&amp;\to(g\thinspace T^n,\ g'\thinspace T^n) \end{aligned}"></p>

> **Theorem.** For every allowed pair (<i>g</i>,<i>g</i>′), put
> 
> 
> <p align="center"><img src="figures/formulas/3f0a5d3a3d.svg" width="244" alt="\begin{aligned} A=g'^{-1}\thinspace S^{-1}\cdot L^{p-1}T\cdot\tilde g\thinspace ST\cr B=g'^{-1}\thinspace S^{-1}\cdot T^{p+1}\cdot g \end{aligned}"></p>
> 
> 
> Then <i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup> Σ(<i>B</i>). More precisely,
> 
> 
> <p align="center"><img src="figures/formulas/47f1fa66be.svg" width="248" alt="\rho(A)\thinspace w=\lambda\thinspace e_1+u^{-1}\thinspace\rho(B)\thinspace e_1"></p>
> 
> 
> where the remainder is <i>λ</i> = <i>J</i>(<i>L</i><sup><i>p</i></sup>) for the first type and <i>λ</i> = <i>u</i><sup>−1</sup><i>J</i>(<i>L</i><sup>−<i>p</i></sup>) for the second.

**In words.** The middle blocks <i>L</i><sup><i>p</i> − 1</sup><i>T</i> and <i>T</i><sup><i>p</i> + 1</sup> are the **heart**: they give the pattern

<p align="center"><img src="figures/formulas/a1bd9fc0b4.svg" width="346" alt="[x+p-1,\ 1,\ x]\quad\longleftrightarrow\quad[x,\ x+p+1]"></p>

where <i>x</i> is absorbed by the moves with <i>T</i>. The matrices <i>g</i> and <i>g</i>′ are the two **flanks**. The remainder <i>J</i>(<i>L</i><sup><i>p</i></sup>) is, up to a unit and mirror image, the Jones polynomial of the torus link <i>T</i>(2,<i>p</i>). To read <i>A</i> and <i>B</i> as a knot and a fraction, one multiplies them by powers of <i>T</i> so that the lower right entries lie between 0 and <i>s</i>; this only changes both sides by the same power of <i>u</i>.

## 3. The proof

**Step 1. A twist.** For every <i>g</i>, <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub> <i>ρ</i>(<i>g</i>). It is enough to check it on <i>S</i> and <i>T</i>. Also <i>ρ</i>(<i>ST</i>)<i>w</i> = <i>u</i><sup>−1</sup><i>K</i><sub>0</sub><i>e</i><sub>1</sub>.

**Step 2. The matrix Λ.** Put <i>X</i> = <i>u</i><sup><i>p</i></sup> and

<p align="center"><img src="figures/formulas/2b7e6b34c7.svg" width="323" alt="\Lambda=\rho(S)^{-1}\bigl(\rho(L^{p-1}T)K_0-\rho(T^{p+1})\bigr)."></p>

A direct computation gives an upper triangular matrix:

<p align="center"><img src="figures/formulas/78ca639c4f.svg" width="174" alt="\Lambda=\begin{pmatrix}u\thinspace\alpha&amp;\kappa\cr 0&amp;u^{-1}\beta\end{pmatrix}"></p>

with

<p align="center"><img src="figures/formulas/568d3c298e.svg" width="191" alt="\begin{aligned} \alpha=\frac{X-N_6X^{-1}}{\delta}\cr \beta=\frac{N_6X-X^{-1}}{\delta}\cr \kappa=\frac{Xu^{-2}-X^{-1}u^{2}}{\delta} \end{aligned}"></p>

At <i>u</i> = 1, it becomes a translation (for <i>p</i> ≠ 0):

<p align="center"><img src="figures/formulas/91965d5b37.svg" width="304" alt="\Lambda=\begin{pmatrix}p&amp;p-2\cr 0&amp;p\end{pmatrix},\quad z\mapsto z+\frac{p-2}{p}"></p>

**Step 3. Assembly.** For **all** <i>g</i> and <i>g</i>′, steps 1 and 2 give

<p align="center"><img src="figures/formulas/eda6d1200d.svg" width="366" alt="\rho(A)w-u^{-1}\rho(B)e_1=u^{-1}\rho(g')^{-1}\thinspace\Lambda\thinspace\rho(g)e_1."></p>

So the theorem holds as soon as Λ<i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> = <i>c</i> <i>ρ</i>(<i>g</i>′)<i>e</i><sub>1</sub> for some scalar <i>c</i>, and then <i>λ</i> = <i>u</i><sup>−1</sup><i>c</i>.

**Step 4. The allowed pairs satisfy this condition.**
- *Start.* Λ<i>e</i><sub>1</sub> is a multiple of <i>e</i><sub>1</sub>, and Λ<i>ρ</i>(<i>L</i><sup><i>p</i></sup>)<i>e</i><sub>1</sub> is a multiple of <i>ρ</i>(<i>R</i>)<i>e</i><sub>1</sub>.
- *Moves.* Λ<i>ρ</i>(<i>T</i>) = <i>ρ</i>(<i>T</i>)Λ and Λ<i>ρ</i>(<i>P</i>) = <i>ρ</i>(<i>P</i>′)Λ. So the condition is kept when <i>g</i> and <i>g</i>′ are multiplied on the left by <i>T</i> and <i>T</i>, or by <i>P</i> and <i>P</i>′. Multiplying on the right by <i>T</i><sup><i>n</i></sup> only multiplies <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> and <i>ρ</i>(<i>g</i>′)<i>e</i><sub>1</sub> by the same power of <i>u</i>. ∎

**What Λ is.** An **intertwiner**: the representation <i>ρ</i>, restricted to the group generated by <i>T</i> and <i>P</i>, and restricted to the group generated by <i>T</i> and <i>P</i>′, are the same up to the change of basis Λ. The two groups are deduced from each other by a translation of (<i>p</i> − 2)/<i>p</i>, which is not in SL<sub>2</sub>(ℤ) for <i>p</i> ≥ 3.

## 4. The golden case, p = 1

For <i>p</i> = 1, Λ = <i>ρ</i>(<i>T</i><sup>−1</sup>). So the pair (<i>g</i>,<i>T</i><sup>−1</sup><i>g</i>) satisfies the condition of step 3 for **every** <i>g</i>, not only for the allowed pairs of §2, and the remainder is a power of <i>u</i>: the trivial knot.

> **Theorem (golden case).** Let <i>a</i>(<i>a</i> + 1) − <i>bs</i> = 1. There is a <i>g</i> such that, with <i>p</i> = 1 and <i>g</i>′ = <i>T</i><sup>−1</sup><i>g</i>, we have
> 
> 
> <p align="center"><img src="figures/formulas/ee3b855fc8.svg" width="197" alt="A\thinspace T^{-1}=\begin{pmatrix}a&amp;b\cr s&amp;a+1\end{pmatrix}"></p>
> 

Moreover, the first column of <i>B</i> is (<i>a</i> − 1,<i>s</i>): the fraction is (<i>a</i> − 1)/<i>s</i>.

The condition <i>a</i>(<i>a</i> + 1) ≡ 1 (mod <i>s</i>) is the equation of 1/<i>φ</i>, the inverse of the golden ratio. So the [golden theorem](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.md) is the case <i>p</i> = 1, with nothing left out.

*Proof.* In terms of the reflection <i>ḡ</i> (conjugation by diag(1,−1)), <i>g̃</i> = <i>SḡS</i><sup>−1</sup>. This gives <i>AT</i><sup>−1</sup> = <i>g</i><sup>−1</sup>(<i>TS</i><sup>−1</sup><i>TS</i>)<i>ḡ</i>. The matrix <i>TS</i><sup>−1</sup><i>TS</i> is <i>kUk̄</i><sup>−1</sup> with <i>U</i> = <i>ST</i> and <i>k</i> = <i>T</i><sup>−1</sup><i>S</i>, so <i>AT</i><sup>−1</sup> = <i>hUh̄</i><sup>−1</sup> with <i>h</i> = <i>g</i><sup>−1</sup><i>k</i>. Every matrix as in the statement, of determinant 1, has this form: this is a classical fact (class number one for ℤ[<i>φ</i>], with a unit of norm −1), proved in Lean by a Euclidean descent. ∎

## 5. The rule on continued fractions

We first found the allowed flanks in a table. For <i>p</i> ≥ 3, both flanks have the numerator <i>N</i> = <i>pM</i>. The right flank is <i>N</i>/(<i>M</i> + <i>e</i>). The left one, read in the opposite direction, is <i>N</i>/<i>l</i> with <i>N</i> − <i>l</i> = <i>M</i> − <i>e</i>. Both fractions must be reduced.

> **Rule.** The coincidence holds, for every <i>x</i>, exactly when <i>M</i>/<i>e</i> is in the orbit of 1/0 under the group <i>G</i><sub><i>p</i></sub> generated by <i>S</i> and <i>T</i><sup><i>p</i></sup>; that is, when <i>M</i>/<i>e</i> has a signed continued fraction whose entries are all multiples of <i>p</i>.

- **It is the same condition as in §2** (**proved** on paper). The change of coordinate <i>z</i> ↦ <i>pz</i> − 1 sends <i>T</i> to <i>T</i><sup><i>p</i></sup> and <i>P</i> to <i>L</i><sup>−<i>p</i></sup>. The group generated by <i>T</i><sup><i>p</i></sup> and <i>L</i><sup><i>p</i></sup> has index 2 in <i>G</i><sub><i>p</i></sub>, up to sign, and <i>S</i> exchanges the two generators, up to sign. So the two orbits of §2, those of ∞ and of 1/<i>p</i>, together form the orbit of ∞ under <i>G</i><sub><i>p</i></sub>. The relation between the two flanks, <i>l</i> = <i>M</i> + <i>e</i> + (<i>p</i> − 2)<i>M</i>, is the action of Λ at <i>u</i> = 1.
- **The reading of the flanks as <i>g</i> and <i>g</i>′** is **computed**, not written as a proof. For 3 ≤ <i>p</i> ≤ 7, the rule was tested on 27,737 pairs of flanks: 855 coincidences, 26,882 failures, no exception (three values of <i>x</i>, modulo a large prime). On a sample, 700 equalities were checked exactly.
- **That there are no other flanks** is **conjectured**. Computed for all denominators up to 3,000, for 3 ≤ <i>p</i> ≤ 12.

## 6. When does such a matrix exist?

Let <i>c</i> = <i>g</i>·∞ and <i>c</i>′ = <i>g</i>′·∞ be two fractions, and <i>P</i><sub><i>c</i></sub> = <i>gTg</i><sup>−1</sup>. Write Σ(<i>c</i>) and <i>J</i>(<i>c</i>) for the two polynomials of <i>g</i>, and <i>J̄</i> for <i>J</i> with <i>u</i> and <i>u</i><sup>−1</sup> exchanged (the mirror image).

> **Criterion.** There is an invertible matrix that commutes with <i>ρ</i>(<i>T</i>) and carries <i>ρ</i>(<i>P</i><sub><i>c</i></sub>) to <i>ρ</i>(<i>P</i><sub><i>c</i>′</sub>) if and only if
> 
> 
> <p align="center"><img src="figures/formulas/0c4377db20.svg" width="203" alt="J(c)\thinspace\bar J(c)=J(c')\thinspace\bar J(c')"></p>
> 
> 
> In the basis (<i>e</i><sub>1</sub>,<i>w</i>) of eigenvectors of <i>ρ</i>(<i>T</i>), it is then, up to a scalar factor,
> 
> 
> <p align="center"><img src="figures/formulas/ca18f43cad.svg" width="267" alt="\Lambda=\begin{pmatrix}\bar J(c')\thinspace\Sigma(c)&amp;0\cr 0&amp;\bar J(c)\thinspace\Sigma(c')\end{pmatrix}"></p>
> 

*Proof.* A matrix commutes with <i>ρ</i>(<i>T</i>) exactly when it is diagonal in this basis. The trace of <i>ρ</i>(<i>T</i>)<i>ρ</i>(<i>P</i><sub><i>c</i></sub>) is 2 − <i>J</i>(<i>c</i>)<i>J̄</i>(<i>c</i>), which proves that the condition is necessary. For the matrix above, Λ<i>ρ</i>(<i>P</i><sub><i>c</i></sub>) − <i>ρ</i>(<i>P</i><sub><i>c</i>′</sub>)Λ is <i>J</i>(<i>c</i>)<i>J̄</i>(<i>c</i>) − <i>J</i>(<i>c</i>′)<i>J̄</i>(<i>c</i>′) times a matrix of rank one, which proves that it is sufficient. It is invertible, over the rational functions of <i>u</i>, because <i>J</i>, <i>J̄</i> and Σ are not zero: at <i>u</i> = 1, they are the denominator, up to sign. ∎

**This criterion is close to known results.** For two-bridge knots, <i>JJ̄</i> determines the <i>Q</i> polynomial, and conversely (Kanenobu, 1989); so the condition says "same <i>Q</i> polynomial". See [PRIOR-WORK.md](PRIOR-WORK.md).

**A matrix is not enough.** To get coincidences, one also needs a starting point, like the heart of §2. The existence of Λ alone gives none.

## 7. A necessary condition for every coincidence

> **Theorem.** Let <i>s</i> ≠ 0. If <i>J</i>(<i>γ</i>) = ±<i>u</i><sup><i>k</i></sup> Σ(<i>γ</i>′), where the first columns of <i>γ</i> and <i>γ</i>′ are (<i>a</i>,<i>s</i>) and (<i>b</i>,<i>s</i>), then <i>s</i> divides (<i>a</i> − <i>b</i>)<i>ab</i> + <i>a</i> + <i>b</i>. In other words,
> 
> 
> <p align="center"><img src="figures/formulas/369f9c6c1a.svg" width="233" alt="a+a^\ast\equiv b-b^\ast \pmod s"></p>
> 
> 
> where the star is the inverse modulo <i>s</i>.

The left side is the trace of <i>γ</i>. Each polynomial carries such a number in its slope at <i>u</i> = 1. The same argument gives <i>a</i> + <i>a</i><sup>∗</sup> ≡ <i>c</i> + <i>c</i><sup>∗</sup> for two knots, and <i>b</i> − <i>b</i><sup>∗</sup> ≡ <i>d</i> − <i>d</i><sup>∗</sup> for two fractions. It is not sufficient.

## 8. Every coincidence starts an infinite family

This was a conjecture, stated after the searches of §9. It is now a theorem, **checked by Lean** (`Germination.lean`).

> **Theorem (germination).** Let <i>A</i> and <i>B</i> be two integer matrices of determinant 1 such that
> 
> 
> <p align="center"><img src="figures/formulas/6b1c19ba19.svg" width="169" alt="J(A)=u^{-1}\thinspace\Sigma(B),"></p>
> 
> 
> with first columns (<i>a</i>,<i>s</i>) and (<i>b</i>,<i>s</i>), and |<i>s</i>| &gt; 2. Then (<i>A</i>,<i>B</i>) is the first term of an infinite family of coincidences, with infinitely many denominators. The family is carried by a matrix <i>X</i> that commutes with <i>ρ</i>(<i>T</i>). At <i>u</i> = 1, <i>X</i> is the translation by <i>t</i>/<i>m</i>, where <i>m</i> = <i>a</i> − <i>b</i> ≠ 0 and <i>t</i> is an integer.

If the two polynomials are only equal up to a unit ±<i>u</i><sup><i>k</i></sup>, replace <i>B</i> by ±<i>T</i><sup><i>j</i></sup><i>B</i> for a suitable <i>j</i>: the fraction only changes by an integer.

*Proof.* Put <i>g</i><sub>1</sub> = <i>A</i>(<i>ST</i>)<sup>−1</sup>, <i>g</i><sub>2</sub> = <i>B</i> and <i>X</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> − <i>ρ</i>(<i>g</i><sub>2</sub>).

**Step 1. A coincidence is a zero.** By step 1 of §3, the lower left entry of <i>X</i> is <i>uJ</i>(<i>A</i>) − Σ(<i>B</i>). So it is zero.

**Step 2. The mirror gives the rest.** Write a bar for the exchange of <i>u</i> and <i>u</i><sup>−1</sup>, and put

<p align="center"><img src="figures/formulas/d9ecb4e8bb.svg" width="147" alt="F=\begin{pmatrix}1&amp;-\delta\cr\delta&amp;1\end{pmatrix}."></p>

For every matrix <i>g</i>,

<p align="center"><img src="figures/formulas/805486b1a7.svg" width="468" alt="\overline{\rho(g)}\thinspace F=F\rho(g),\qquad \overline{K_0}\thinspace F=FK_0,\qquad\text{so}\quad\overline{X}\thinspace F=FX."></p>

The equality <i>X</i><sub>21</sub> = 0 is an equality of polynomials, so it stays true when <i>u</i> and <i>u</i><sup>−1</sup> are exchanged: <i>X̄</i><sub>21</sub> = 0 too. The second row of the last equality then gives <i>X̄</i><sub>22</sub> = <i>X</i><sub>11</sub> and <i>X̄</i><sub>22</sub> = <i>δX</i><sub>12</sub> + <i>X</i><sub>22</sub>. So <i>X</i><sub>11</sub> − <i>X</i><sub>22</sub> = <i>δX</i><sub>12</sub>, which says exactly that <i>X</i> commutes with <i>ρ</i>(<i>T</i>).

**Step 3. The germination point.** Put <i>h</i> = <i>g</i><sub>2</sub><sup>−1</sup><i>g</i><sub>1</sub> and

<p align="center"><img src="figures/formulas/c384d24306.svg" width="334" alt="P=h\thinspace\tilde T\thinspace h^{-1},\qquad Q=g_1\thinspace\widetilde{(g_2^{-1}Tg_2)}\thinspace g_1^{-1}."></p>

Let <i>Y</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> and <i>G</i> = <i>ρ</i>(<i>g</i><sub>2</sub>), so <i>X</i> = <i>Y</i> − <i>G</i>. Then <i>XG</i><sup>−1</sup><i>Y</i> = <i>YG</i><sup>−1</sup><i>X</i>, because both are <i>YG</i><sup>−1</sup><i>Y</i> − <i>Y</i>. The rule <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub><i>ρ</i>(<i>g</i>) gives <i>ρ</i>(<i>P</i>)<i>G</i><sup>−1</sup><i>Y</i> = <i>G</i><sup>−1</sup><i>Yρ</i>(<i>T</i>) and <i>ρ</i>(<i>Q</i>)<i>Y</i> = <i>YG</i><sup>−1</sup><i>ρ</i>(<i>T</i>)<i>G</i>. With <i>Xρ</i>(<i>T</i>) = <i>ρ</i>(<i>T</i>)<i>X</i>, we get

<p align="center"><img src="figures/formulas/294dd1ec16.svg" width="528" alt="X\rho(P)\thinspace G^{-1}Y=XG^{-1}Y\rho(T),\qquad \rho(Q)X\thinspace G^{-1}Y=YG^{-1}X\rho(T)"></p>

The two right sides are equal. The matrix <i>G</i><sup>−1</sup><i>Y</i> is invertible, because det <i>K</i><sub>0</sub> = −(<i>δ</i><sup>2</sup> + 1) is not zero. So <i>Xρ</i>(<i>P</i>) = <i>ρ</i>(<i>Q</i>)<i>X</i>.

**Step 4. The family.** By step 3 of §3, the matrices

<p align="center"><img src="figures/formulas/31ad7679a2.svg" width="358" alt="A_n=Q^{-n}\thinspace g_1\thinspace\widetilde{P^n}\thinspace ST,\qquad B_n=Q^{-n}\thinspace g_2\thinspace P^n"></p>

satisfy <i>J</i>(<i>A</i><sub><i>n</i></sub>) = <i>u</i><sup>−1</sup>Σ(<i>B</i><sub><i>n</i></sub>) for every <i>n</i>.

**Step 5. It does not stop.** The denominator of <i>A</i><sub><i>n</i></sub> and <i>B</i><sub><i>n</i></sub> is <i>s</i> + <i>nα</i> − <i>n</i><sup>2</sup><i>m</i><sup>2</sup><i>s</i><sup>3</sup>, for an integer <i>α</i>. The coefficient of <i>n</i><sup>2</sup> is not zero: if <i>m</i> = 0, the determinants force <i>s</i> to divide 2. ∎

**Knots, not only denominators** (**checked by Lean**, `Knots.lean`). An even denominator gives a link with two components. If <i>s</i> is odd, the terms of even rank keep an odd denominator, <i>s</i> + 2<i>nα</i> − 4<i>n</i><sup>2</sup><i>m</i><sup>2</sup><i>s</i><sup>3</sup>, and take infinitely many values. Since |<i>s</i>| is the determinant of the rational knot <i>s</i>/(−<i>a</i>) (a classical invariant), the family contains infinitely many distinct rational knots, and infinitely many distinct fractions.

**Example.** The coincidence 5/(−2) with 1/5 gives 95/(−53) with 54/95, then 445/(−258) with 259/445, and so on. The coincidence 19/(−7) with 4/19 gives the denominators 19, 51965, 227411...

**The germination point is explicit.** <i>P</i> fixes the fraction <i>h</i>·0, whose denominator is exactly |<i>m</i>| <i>s</i>. A search had found, for 767 coincidences, a point with a denominator linked to <i>s</i> and to the step. For 755 of them, the denominator found is |<i>m</i>| <i>s</i> (**computed**). The 12 others have a smaller one.

**What the theorem does not say.** It starts from a coincidence, and does not say where the first ones come from. It does not say that the family contains every coincidence with the same matrix <i>X</i>.

## 9. Other hearts, and open questions

**The general heart** (**checked by Lean**, `seed_laurent`). Steps 3 and 4 work for any two middle blocks. So each pair of blocks gives its own matrix Λ, and its own families when this matrix is an intertwiner.

**A second heart, with the same Λ** (**checked by Lean**, `six_laurent`). Another pair of blocks gives exactly (<i>u</i><sup>2</sup> + <i>u</i><sup>−2</sup>)Λ, where Λ is the matrix of <i>p</i> = 3. So it has the same allowed pairs, and its remainder is multiplied by <i>u</i><sup>2</sup> + <i>u</i><sup>−2</sup>, the polynomial of the Hopf link.

**Seven other hearts are known** (the first is the one above; the families of the six others are now **checked by Lean** as well, `NewHearts.lean`). Below 30,000, for <i>a</i> − <i>b</i> = <i>p</i> between 3 and 9, there are 741 coincidences. The theorem gives 516 of them, and these hearts give the 225 others:

| Step, up to a whole number | Number of cases | Remainder |
| --- | --- | --- |
| 1/3, the second heart | 71 | the product of the polynomials of <i>T</i>(2,2) and <i>T</i>(2,3) |
| 2/3 | 10 | not a torus link |
| 1/2 | 8 | not a torus link |
| 6/7 | 97 | the polynomial of the rational knot 7/2 |
| 3/4 | 16 | not a rational knot |
| 8/9 | 20 | not a rational knot |
| 5/9 | 3 | not a rational knot |

**The last four were found last.** An example is the knot 89/(−27) with the fraction 20/89; it comes from the pair 19/(−11) and 4/19. For each of these hearts, the group generated by <i>T</i> and a few intertwined copies of <i>T</i>, applied to a small number of starting points, gives back every case (**computed**).

**Before the theorem of §8**, the same statement was checked case by case (**checked by Lean**, `EveryFamily.lean`). Take a coincidence, with its two matrices <i>g</i><sub>1</sub>, <i>g</i><sub>2</sub> and <i>X</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> − <i>ρ</i>(<i>g</i><sub>2</sub>). If two integer matrices <i>p</i>, <i>q</i> satisfy <i>Xρ</i>(<i>p</i>) = <i>ρ</i>(<i>q</i>)<i>X</i>, then the pairs (<i>p</i><sup><i>n</i></sup>,<i>q</i><sup><i>n</i></sup>) give a coincidence for every <i>n</i>. A small program checks this equality with exact polynomials, and Lean proves that the program is correct (`family_of_good`). It was run on two lists:

| List | Coincidences | What Lean proves for each one |
| --- | --- | --- |
| <i>s</i> &lt; 3,000, one for each polynomial | 767 | it is the first term of an infinite family, with growing denominators |
| <i>s</i> &lt; 30,000 and <i>a</i> − <i>b</i> between 3 and 9 | 741 | the same |

Lean does not say that the lists are complete. This comes from the searches (**computed**).

**Two conditions on the first seeds** (**checked by Lean**, `Palindrome.lean` and `Seeds.lean`). Put <i>h</i> = <i>g</i><sub>2</sub><sup>−1</sup><i>g</i><sub>1</sub>, as in §8, and <i>M</i> = <i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub> − <i>I</i>. Both depend only on <i>h</i>, the "DNA" of the coincidence. If (<i>A</i>,<i>B</i>) is a coincidence, there are Laurent polynomials <i>x</i> and <i>y</i>, with <i>x</i>(1) = <i>a</i> − <i>b</i>, such that

*the polynomial is a half times its mirror:*

<p align="center"><img src="figures/formulas/28369d977c.svg" width="218" alt="-\delta^2-\mathrm{tr}\bigl(\rho(h)K_0\bigr)=\bar x\thinspace x"></p>

*and the ideal generated by the entries of <i>M</i> is generated by <i>x̄</i>, <i>y</i> and <i>x</i>:*

<p align="center"><img src="figures/formulas/d0c26831f8.svg" width="429" alt="\bigl(M_{11},M_{12},M_{21},M_{22}\bigr)=\bigl(\bar x,\ y,\ x\bigr),\qquad \delta\thinspace y=\bar x-x"></p>

The left side of the first equality is always a palindrome; the condition says that it splits into a half and its mirror image. *Proof.* <i>ρ</i>(<i>g</i><sub>2</sub>)<i>M</i> = <i>X</i>, which is triangular with diagonal (<i>x̄</i>,<i>x</i>) by §8. The first condition is det <i>X</i>. For the second, <i>ρ</i>(<i>g</i><sub>2</sub>) is invertible, so <i>M</i> and <i>X</i> have the same ideal of entries. ∎

The matrix <i>hW</i> has determinant −1 and trace −(<i>a</i> − <i>b</i>)<sup>2</sup>, so for each <i>a</i> − <i>b</i> there are finitely many classes. What the two conditions give (the conditions are **checked by Lean**; whether a class satisfies them is **computed**):

| <i>a</i> − <i>b</i> | Classes | Fail a condition | Pass both | Pass both and give coincidences |
| --- | --- | --- | --- | --- |
| 1 to 26 | 665 | 563: excluded | 102 | 102 |
| 27 to 34, predicted before the search | 644 | 578: excluded | 66 | 64 found; 2 not found up to 100,000 |

For <i>a</i> − <i>b</i> from 1 to 26, the two conditions are exactly the classes that give coincidences. For 27 to 34, the predictions were written down before the search, and 64 of the 66 were confirmed; the two others are the classes (1,9,11,2,2) and (1,2,2,11,9) of <i>a</i> − <i>b</i> = 28, which look like the confirmed ones. For each of the 166 classes that give coincidences, one coincidence is checked with exact Laurent polynomials ([list](research/10-first-seeds/coincidences.tsv); **computed**, not Lean), and the smallest starting point found has a denominator at most 13 times <i>a</i> − <i>b</i>. For the two classes of <i>a</i> − <i>b</i> = 28, there is none up to 100,000, about 3,600 times <i>a</i> − <i>b</i> (for (1,9,11,2,2): 1.56 billion candidates in the five rotations of the word, each time with |<i>c</i>| ≤ 3; for the mirror (1,2,2,11,9): the same, also up to 100,000). These two classes are each other's mirror (the word read backwards), and in the table a class and its mirror always have the same status (an observation, not a theorem). Their half is an irreducible polynomial of degree 13, and for the five rotations of the word the forced fraction fails exactly (a non-zero polynomial; **computed** with exact polynomials, and found independently by ChatGPT). So we first conjectured that the two conditions are also sufficient, but these two classes make it doubtful: a third condition may be missing. The 21 classes that the first condition alone left open all fail the second.

**Why a class is excluded.** Most reasons are elementary (**checked by Lean** as general statements, `Sterile.lean`). For <i>u</i> on the unit circle, det <i>M</i> = |<i>x</i>|<sup>2</sup>, so it cannot be negative: this excludes 1,095 of the 1,141 classes. In a finite field where <i>u</i><sup>−1</sup> is the conjugate of <i>u</i>, if det <i>M</i> = 0, then <i>x</i>, <i>x̄</i> and <i>y</i> vanish together, so <i>M</i> = 0: this excludes 8 more, and 22 more with the same argument on <i>u</i><sup>2</sup> (that variant is written here only, not in Lean). The 16 others need the comparison of ideals. The reason for each class is in a [plain table](research/10-first-seeds/classes.tsv).

**The exact form of the question** (**checked by Lean**, `Converse.lean`). Write <i>v</i><sub><i>c</i></sub> = <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> for the quantum vector of the fraction <i>c</i> = <i>g</i>·∞. Then:

<p align="center"><img src="figures/formulas/f23da1e66a.svg" width="748" alt="h\ \text{is the DNA of a coincidence}\iff M e_1=z\thinspace v_c\ \text{for a fraction }c\text{ and a Laurent polynomial }z"></p>

The coincidence is then <i>g</i><sub>2</sub> = <i>g</i><sup>−1</sup>, <i>g</i><sub>1</sub> = <i>g</i><sup>−1</sup><i>h</i>, and <i>z</i> = <i>x̄</i>. Two facts make this work: a coincidence is exactly a zero corner (<i>J</i>(<i>g</i><sub>1</sub><i>ST</i>) − <i>u</i><sup>−1</sup>Σ(<i>g</i><sub>2</sub>) = <i>u</i><sup>−1</sup><i>X</i><sub>21</sub>), and <i>ρ</i> depends only on the integer matrix (`Presentation.lean`). Changing <i>h</i> inside its class conjugates <i>M</i> by some <i>ρ</i>(<i>g</i>). So **a class gives coincidences if and only if <i>Mv</i><sub><i>c</i></sub> is a multiple of <i>v</i><sub><i>c</i>′</sub> for two fractions <i>c</i> and <i>c</i>′**. At <i>u</i> = 1, <i>c</i>′ is fixed by <i>c</i>; this is exactly what the searches test, one fraction <i>c</i> at a time. What is missing for sufficiency is a reason why such a fraction exists when the two conditions hold.

Tests at points add nothing: at the roots of unity of order 2<i>n</i> for <i>n</i> ≤ 5, and exactly in the finite fields 𝔽<sub><i>l</i></sub> for <i>l</i> ≤ 71. Three global tests separate nothing either: the class group of the field of the half <i>x</i> (trivial whenever it is defined, for the 168 classes that pass both conditions), and the real values of <i>u</i><sup>2</sup>, positive or negative. They do not even exclude the 16 classes that only the ideals exclude, so an obstruction for the two open classes, if there is one, must be of the same global kind. One more observation (**computed**): 9 of the 16 classes excluded by the ideals have a point, modulo a prime, where the half <i>x</i> meets its mirror <i>x̄</i> away from the centre <i>u</i> = ±1; there <i>δ</i> ≠ 0, and the mirror forces <i>M</i> to vanish, which it does not. The 7 others (<i>a</i> − <i>b</i> = 18, 22, 30, 34) are different: at the points where <i>x</i> meets <i>x̄</i>, <i>M</i> does vanish, and the ideals differ in a way that no single point shows. The two open classes meet their mirror only at the centre, where <i>δ</i> = 0 and the mirror says nothing. So if they are sterile, the reason is either at the centre or of this second, global kind. A test at the centre (an expansion around <i>u</i> = 1 modulo 7, 49 or a power of 2) excludes every sterile class tried for which 7 divides <i>a</i> − <i>b</i>, apart from those excluded by the ideals, and no class that gives coincidences; the two open classes pass it, modulo 7 up to order 4, modulo 49 up to order 3, modulo 343 at order 2, and modulo 16 and 32 at order 3 (**computed**). The programs are in [research/10-first-seeds](research/10-first-seeds/).

**A precise target** (six agents, [research/11-parallel-agents](research/11-parallel-agents/README.md)). For an admissible <i>c</i>, the cross determinant <i>D</i><sub><i>c</i></sub>(<i>u</i>) = det(<i>Mv</i><sub><i>c</i></sub>,<i>v</i><sub><i>c</i>′</sub>) always vanishes to order 2 at <i>u</i> = 1; the next coefficient is an integer <i>d</i><sub>2</sub>(<i>c</i>), a sum of Dedekind–Rademacher type, and a coincidence forces <i>d</i><sub>2</sub>(<i>c</i>) = 0. For the open class, <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 for all 43,578 admissible <i>c</i> up to denominator 1,000 (**computed**). Its values are all multiples of 240, and their smallest absolute value is 1,680, reached again and again. So it would be enough to prove that <i>d</i><sub>2</sub>(<i>c</i>) never vanishes, for instance that |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680. This is a precise Diophantine question, still open.

**The mirror of <i>E</i>** (**checked by Lean**, `Mirror.lean`, theorem `mirror_D`). The point <i>E</i>·<i>c</i> is the fraction of the word <i>hg̃S</i>, because <i>g̃</i> = <i>WgW</i>. For all words <i>h</i>,<i>g</i>,<i>g</i>′ and every <i>u</i> with 1 + <i>δ</i><sup>2</sup> ≠ 0,
det(<i>Mv</i><sub><i>hg̃S</i></sub>, <i>v</i><sub><i>hg̃</i>′<i>S</i></sub>)(<i>u</i>) = − det(<i>Mv</i><sub><i>g</i></sub>, <i>v</i><sub><i>g</i>′</sub>)(<i>u</i><sup>−1</sup>).
So replacing the pair (<i>c</i>,<i>c</i>′) by (<i>E</i>·<i>c</i>,<i>E</i>·<i>c</i>′) reverses the polynomial <i>D</i><sub><i>c</i></sub> (mirror <i>u</i> ↔ <i>u</i><sup>−1</sup>), up to the sign and the power of <i>u</i> that come from the choice of words. The proof uses only the mirror <i>F</i> of the germination theorem, the twin relation <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub><i>ρ</i>(<i>g</i>) and the fact that <i>M</i> commutes with <i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub>. The double zero at <i>u</i> = 1 is its own mirror image, so |<i>d</i><sub>2</sub>(<i>E</i>·<i>c</i>)| = |<i>d</i><sub>2</sub>(<i>c</i>)| (**checked by Lean**, `mirror_DL` and `mirror_d2`: in ℤ[<i>u</i>,<i>u</i><sup>−1</sup>], if <i>D</i><sub><i>c</i></sub> = (<i>u</i> − 1)<sup>2</sup><i>Q</i> with <i>d</i><sub>2</sub>(<i>c</i>) = <i>Q</i>(1), then <i>D</i><sub><i>E</i>·<i>c</i></sub> = (<i>u</i> − 1)<sup>2</sup><i>Q</i>′ with <i>Q</i>′(1) = −<i>Q</i>(1); the factor <i>Q</i> is unique, `factor_unique`; that <i>D</i><sub><i>c</i></sub> does vanish to order 2, so that the factorisation exists, is now **checked by Lean** too, `DoubleZero.lean`). The question is therefore reduced to the orbits of <i>E</i>; the 11 values of <i>c</i> with |<i>d</i><sub>2</sub>| = 1680 below 1,000 fall into 9 different orbits (**computed**), and there is no other symmetry: the matrices commuting with <i>E</i> are ±<i>E</i><sup><i>k</i></sup> (**written proof**).

**A parabolic law** ([research/11-parallel-agents/V](research/11-parallel-agents/V/PARABOLIC.md)). Let <i>c</i><sub>0</sub> be admissible, <i>P</i> the parabolic matrix fixing it and <i>t</i> = det(<i>f</i>,<i>f</i><sub>0</sub>). Then <i>d</i><sub>2</sub>(<i>P</i><sup><i>k</i></sup><i>c</i>) = <i>d</i><sub>2</sub>(<i>c</i>) + <i>d</i><sub>2</sub>(<i>c</i><sub>0</sub>) <i>k</i><sup>2</sup><i>t</i><sup>2</sup> + <i>k</i> <i>s</i>(<i>c</i>,<i>c</i><sub>0</sub>) for every <i>k</i>, with <i>s</i> independent of <i>k</i>. An exact identity for the polynomials is **checked by Lean** (`parabolic_D`); the expansion at <i>u</i> = 1 is a **written proof**. Found by computation by an agent, together with two facts still only **computed**: if <i>d</i><sub>2</sub>(<i>c</i><sub>0</sub>) = 0, then <i>P</i> is an exact symmetry, as in every fertile class tested; for the open class, no such second symmetry is known.

**Quantum rationals and lens spaces** ([research/11-parallel-agents](research/11-parallel-agents/README.md)). Our quantum vectors are the <i>q</i>-rationals of Morier-Genoud and Ovsienko: <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> gives [<i>g</i>·∞]<sub><i>q</i></sub> with <i>q</i> = <i>u</i><sup>2</sup> (**checked by Lean**, `QRational.lean`). The point <i>u</i> = 1 is <i>t</i> = −1 for the Jones polynomial, the point of the determinant. With <i>n</i> the common determinant of the two knots attached to <i>c</i>, and <i>S</i><sub>22</sub>(<i>a</i>,<i>n</i>) the sum over <i>j</i> mod <i>n</i> of <i>B̄</i><sub>2</sub>(<i>j</i>/<i>n</i>)<i>B̄</i><sub>2</sub>(<i>aj</i>/<i>n</i>), one has <i>d</i><sub>2</sub> = ±[30<i>n</i><sup>2</sup>(<i>S</i><sub>22</sub>(<i>b</i>,<i>n</i>) − <i>S</i><sub>22</sub>(<i>a</i>,<i>n</i>)) − 2<i>n</i> + 2/<i>n</i>] (**written proof**, checked exactly on thousands of values). Through a sum of cosecants, this compares the Reidemeister torsions of the two lens spaces <i>L</i>(<i>n</i>,<i>a</i>) and <i>L</i>(<i>n</i>,<i>b</i>), the double branched covers (**computed**). But the equation alone has accidental solutions that are not coincidences, the first at <i>n</i> = 601 (**computed**): a proof that <i>d</i><sub>2</sub> ≠ 0 must use the class itself, not only the size or the arithmetic of these sums.

**The mod-7 law** (**checked by Lean**, `L7Mod7.lean`). For the open class (1,9,11,2,2), <i>d</i><sub>2</sub> <i>n</i> ≡ 2 − 4<i>n</i><sup>2</sup> (mod 7), where <i>n</i> is the common determinant of the two knots; so <i>d</i><sub>2</sub> ≠ 0 unless <i>n</i> ≡ ±2 (mod 7). A coincidence could only occur in that residue class, and |<i>d</i><sub>2</sub>| = 1680 = 240·7 is the smallest non-zero value there.

**Parity** ([research/11-parallel-agents/E2](research/11-parallel-agents/E2/REPORT.md)). If the sum of the word is even (<i>E</i> mod 2 is an involution), then <i>d</i><sub>2</sub>(<i>c</i>) is odd for every admissible <i>c</i>, so the class gives no coincidence: this covers 571 of the 1,309 classes at once (**checked by Lean**, `E2Bridge.lean`, theorem `d2_odd`; that "even sum" means "involution mod 2" is a short written proof). The twins have an odd sum and <i>E</i> ≡ <i>I</i> mod 2, and no 2-adic invariant of <i>E</i> can exclude them (**written proof**).

**A far search** ([research/11-parallel-agents/S2](research/11-parallel-agents/S2/REPORT.md)). Parametrising the candidates by the common determinant <i>n</i> of the two knots, and computing <i>d</i><sub>2</sub> exactly in <i>O</i>(log <i>n</i>), there is no zero of <i>d</i><sub>2</sub>, hence no coincidence, for the two open classes up to <i>n</i> = 10<sup>11</sup>: 516,767,887 candidates each (**computed**; the method finds again every known coincidence of the fertile classes tried). The completeness of this search is a **written proof** (every candidate lies in the form class of agent T, and <i>n</i> is prime to <i>a</i> − <i>b</i> = 28; [research/11-parallel-agents/CP](research/11-parallel-agents/CP/REPORT.md)), so the statement rests only on proofs and on the computation. The values of <i>d</i><sub>2</sub> fall on discrete levels, all multiples of 240; level 0 never appears and |<i>d</i><sub>2</sub>| ≥ 1680 throughout, while every fertile class reaches level 0.

**Open.**
1. Are there other flanks for the heart of §2? We conjecture that there are none.
2. Where do the first coincidences come from? Two necessary conditions are known (above), and the exact form of the question (`Converse.lean`). Whether the two conditions are sufficient is open; the two classes of <i>a</i> − <i>b</i> = 28 are the test.
3. Which pairs of fractions have a starting point, and not only a matrix Λ?
4. Is there a topological reason, on the knots themselves?

## 10. Synthesis, and what we deduce from it

**In five points.**
1. Every coincidence <i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup>Σ(<i>B</i>) starts an infinite family (§8, **Lean**). The census of the first coincidences, for <i>a</i> − <i>b</i> from 1 to 34, has 1,309 classes: 166 give coincidences, 1,141 do not, and 2 are open, the twins (1,9,11,2,2) and (1,2,2,11,9).
2. Everything reduces to one integer <i>d</i><sub>2</sub>(<i>c</i>), which a coincidence forces to vanish. It is a difference of two Bernoulli (Dedekind-type) sums of the two knots, that is of two "intensities" of the lens spaces <i>L</i>(<i>n</i>,<i>a</i>) and <i>L</i>(<i>n</i>,<i>b</i>), which have the same fundamental group (**written proof**).
3. The local laws are proved: an even word sum excludes the class (571 classes, **Lean**); for the twins, <i>d</i><sub>2</sub> ≠ 0 unless <i>n</i> ≡ ±2 (mod 7) (**Lean**).
4. For the twins there is no coincidence with <i>n</i> ≤ 10<sup>11</sup> (**computed**, the completeness of the search is a written proof).
5. What remains is global: the residue classes <i>n</i> ≡ ±2 (mod 7), beyond 10<sup>11</sup>.

**Deductions** (each says how sure it is).
1. *The zeros are not accidents.* In every fertile class tested, every zero of <i>d</i><sub>2</sub> is a true coincidence, at all orders (3,059 of 3,059 and 57,831 of 57,831, **computed**), and a true starting point is the same thing as an extra parabolic symmetry: <i>M</i> intertwines two parabolic matrices (**written proof**). So a zero is the existence of an algebraic object, not a value hit by chance. A heuristic that treats <i>d</i><sub>2</sub> as random (about 1 % per decade for level 0, [research/11-parallel-agents/HE](research/11-parallel-agents/HE/README.md)) is therefore probably too pessimistic; the sterility of the twins looks like a rigidity question, not a probability question (**interpretation**).
2. *Everything local is read off <i>m</i> = 28.* 28 = 2<sup>2</sup>·7 gives the laws at 2 (parity, mod 16) and at 7, and 28<sup>4</sup> + 4 = 730·842 (Sophie Germain's identity <i>m</i><sup>4</sup> + 4 = (<i>m</i><sup>2</sup> − 2<i>m</i> + 2)(<i>m</i><sup>2</sup> + 2<i>m</i> + 2)) gives the primes 5, 73 and 421 of the class groups. The 2-adic data depend only on <i>m</i>, which the twins share with fertile classes (**written proof**). So no purely local proof can exist; if the twins are sterile, it is a global phenomenon, of the kind of failures of the Hasse principle (**deduction**).
3. *Inside a class all candidates look alike.* Whether a point (tr <i>X</i>,tr <i>G</i>,tr <i>XG</i>) of the Markoff-type surface can be realised depends only on the class, so no class invariant separates starting points from the others (**written proof**, agent MK). A proof must look at the shape of the starting points, not at the class.
4. *A strategy follows.* The starting points of fertile classes have shapes (their pumps, their traces, their point on the Markoff-type surface). For the shape of the smallest starting point of the closest fertile class (1,1,1,2,1,2,1,2,6), the twins cannot realise it, by a class-group argument (**written proof**). If the starting points had only finitely many shapes, and each could be excluded this way, the twins would be sterile (**open strategy**).
5. *Intensity is not enough; the phase matters.* <i>d</i><sub>2</sub> is an even coefficient and does not see orientation; the odd coefficients (the "phase", which changes sign in the mirror) separate every accidental solution from the true coincidences (**computed**). Asking for both at once is much stronger than <i>d</i><sub>2</sub> = 0 alone, and the twins are chiral (**direction to explore**).
6. *A result beyond the twins.* The parity theorem is a one-addition test: if the sum of the word is even, there is no coincidence (**Lean**). It excludes almost half of the classes, and is probably the most directly usable result of this section.

**Modular forms say nothing more** ([agent MF](research/11-parallel-agents/README.md#agent-mf-eisenstein-or-cusp-forms-purely-eisenstein)). Under the subgroup of index 336 that preserves admissibility (a conjugate of the congruence subgroup of level 196), <i>d</i><sub>2</sub> changes by a weight-4 cocycle whose class is purely Eisenstein: Hecke eigenvalues 1 + <i>p</i><sup>3</sup> for <i>p</i> = 3,5,11, no cusp-form part (**computed**). The class is the same for the twins and for fertile classes, so it cannot separate them. It does reduce the question to one orbit, that of <i>f</i><sub>1</sub> = (−5,17), and one cocycle equation (**written proof**). [Agent MU](research/11-parallel-agents/README.md#agent-mu-the-lead-of-murakami-eichler-integrals-a-clean-formula-but-no-bound) writes <i>d</i><sub>2</sub> as the radial limit of an Eichler integral of weight 4, a quantum modular form (**computed numerically**); but the same shape holds for fertile classes, which do have zeros, so this alone gives no bound.

**In pictures.** The first figure is exact: the fractions coloured by parity, and the axis of <i>E</i> between its two fixed points, the roots of 259<i>x</i><sup>2</sup> − 183<i>x</i> − 116 = 0, about −0.403 and 1.110. The second is schematic: it shows the shape of the surface <i>X</i><sub>0</sub>(28) (genus 2, 6 cusps) and the closed loop that the axis draws on it, but not its true path. The third sums up where the twins stand.

<p align="center"><img src="figures/twins_farey.svg" alt="The Farey tessellation between -0.7 and 1.4, with the fractions coloured by parity (odd/odd, odd/even, even/odd). A large gold arc, the axis of E, goes from -0.403 to 1.110. E mod 2 keeps all three colours." width="860"></p>

<p align="center"><img src="figures/twins_surface.svg" alt="A surface with two holes (genus 2) and six cusps. A dashed gold loop goes around both holes: the axis of E closed up, of length about 13.3. The drawing is schematic." width="860"></p>

<p align="center"><img src="figures/twins_status.svg" alt="Status of the twins. Lean: if n is not congruent to plus or minus 2 mod 7, no coincidence; double zero and mirror. Computed: no coincidence up to 10 to the 11; |d2| at least 1680 up to denominator 1000. Written proof: no other symmetry. Open: n congruent to plus or minus 2 mod 7 and n beyond 10 to the 11." width="860"></p>

**What we would do next.** Write a short note with the parity theorem, the reduction to <i>d</i><sub>2</sub>, the mod-7 law, the search up to 10<sup>11</sup> and the open question stated with the strategy of shapes, and submit it to specialists of Dedekind sums, of <i>q</i>-rationals or of knots.
