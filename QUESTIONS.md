<p align="center"><b><a href="README.md">Home</a></b> · <b><a href="THEOREM.md">The theorem</a></b> · <b><a href="QUESTIONS.fr.md">Français</a></b></p>

# The questions behind the twins

Everything on this page is a **question** or an **interpretation**, not a result. The results, each with its status, are in the [README](README.md#6-the-open-question-the-twins) and in [§9 and §10 of the theorem](THEOREM.md#10-synthesis-and-what-we-deduce-from-it).

## 0. The central question

> **Is there an element γ of the group Γ′ such that C̃<sub>γ</sub>(f<sub>1</sub>) = −d<sub>2</sub>(f<sub>1</sub>)?**

Here Γ′ is the group that keeps the admissible points, C̃ is the Eisenstein cocycle that says how <i>d</i><sub>2</sub> changes along Γ′, and f<sub>1</sub> = (−5, 17) is a point of the only orbit where a zero is still possible ([agent MF](research/11-parallel-agents/README.md#agent-mf-eisenstein-or-cusp-forms-purely-eisenstein), **written proof**).

- If the answer is **no**, the two twin classes are sterile.
- If the answer is **yes**, we get a candidate, a point where <i>d</i><sub>2</sub> = 0, which still has to be checked at every order.

**The research programme:** determine the image of the cocycle on the admissible orbit, **beyond congruences** (size, sign, structure), and prove that the forbidden value is not in it. Congruences alone will not do: on the 22 moduli tested, none excludes the forbidden value (**computed**, [agent QC2](research/11-parallel-agents/README.md#agent-qc2-qc-finished-no-local-obstruction-the-number-240-is-not-forced)). Everything else on this page (Farey, modulo 7, Eisenstein, Fricke geometry, physics) is a tool for this question.

## 1. The mathematical question

Among the 1,309 classes of coincidences with <i>a</i> − <i>b</i> from 1 to 34, two are undecided: the twins (1,9,11,2,2) and (1,2,2,11,9). A coincidence needs an integer <i>d</i><sub>2</sub>(<i>c</i>) to vanish.

> **Question 1.** For the class (1,9,11,2,2), is <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 for every admissible <i>c</i>? For example, is |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680 always?

What is known: no zero up to 10<sup>11</sup> (**computed**); a zero is only possible when <i>n</i> ≡ ±2 (mod 7) (**Lean**); the question reduces to one orbit and one equation (**written proof**).

## 2. Why the usual tools are not enough

The twins pass every local test: modulo 2, modulo 7, the class groups. These tests give the same answer for the twins as for some fertile classes (**written proof**). The modular structure of <i>d</i><sub>2</sub> is also the same as in fertile classes, which do have zeros (**computed**).

> **Question 2.** What separates the twins from the fertile class (1,1,1,2,1,2,1,2,6), which has the same <i>m</i> = 28, the same order and the same genus, and yet has zeros?

The only difference found so far is a quadratic form attached to each class. An agent is comparing these forms now.

## 3. Three questions about the question

**A hidden global obstruction?** In arithmetic geometry, an equation can have solutions modulo every number and still have no solution at all: the local-global principle fails. Sometimes the reason is a hidden invariant that only sees the whole object, such as the Brauer–Manin obstruction (Manin, 1970). The twins look like this: nothing local excludes them.

> **Question 3.** Is there a global invariant, computable for every class, that is zero for fertile classes and non-zero for the twins? Such an invariant would be a new object, not only a proof.

**True by structure, or true by chance?** Some statements are true for no deep reason, like a string of digits that happens never to appear in the first billion digits of π. They cannot be proved except by checking, which is impossible here because the search is infinite. Our data lean towards structure: in every fertile class tested, every zero of <i>d</i><sub>2</sub> found was a real coincidence, with an extra symmetry, never an accident (**computed**). But a heuristic that treats <i>d</i><sub>2</sub> as random cannot exclude a late zero either (**computed**, agent HE).

> **Question 4.** Is the sterility of the twins a rigid fact, with a reason, or a fact that is true by chance?

**Could it be unprovable?** In general, there is no algorithm that decides whether an equation in integers has a solution (Matiyasevich, 1970). For our question there is a subtle point. If a coincidence existed, one could find it and check it. So if the question were unprovable, there would be no coincidence: the twins would be sterile, without a proof. This is logically possible, but very rare for such a concrete statement, and we do not expect it.

> **Question 5.** Is Question 1 decidable in practice, by a finite argument?

## 4. What physics might bring

The objects of this work also live in physics. These are known facts, not our results:

- The Jones polynomial comes from a quantum field theory, Chern–Simons theory, where a knot is the path of a particle (Witten, 1989).
- Gravity in 2+1 dimensions can also be written as a Chern–Simons theory (Witten, 1988). So the same language describes knots and a simple model of gravity.
- Lens spaces <i>L</i>(<i>n</i>,<i>a</i>), which appear in our sums, are spaces where these quantum invariants can be computed exactly (Jeffrey, 1992).
- Quantum modular forms, which is what <i>d</i><sub>2</sub> turns out to be (**computed numerically**, agent MU), were introduced from quantum invariants of 3-dimensional spaces (Zagier, 2010).
- The states of certain black holes have been counted with sums over Farey fractions ("A Black Hole Farey Tail", Dijkgraaf, Maldacena, Moore and Verlinde, 2000): the same Farey tessellation as in our figure of the twins.

The local-global tension also has a physical image: local laws at each point, and a global shape of space that the local laws do not see. In our problem, the local tests see nothing, and the answer may sit in the global geometry of the surface <i>X</i><sub>0</sub>(28), its cusps and its closed loop (**interpretation**).

**Closed orbits and hidden symmetry** (**interpretation**). A classical orbit in a 1/r potential, a planet or a classical electron, closes up because of a hidden symmetry (the Runge–Lenz vector). In our problem, every zero found in a fertile class comes with an extra symmetry: <i>M</i> intertwines two parabolic matrices (**written proof** that a soil is equivalent to this, agent Z). The twins seem to have no extra symmetry: the only matrices that commute with <i>E</i> are ±<i>E</i><sup><i>k</i></sup> (**written proof**). In this image, they would be an orbit that never closes. Two more analogies: <i>d</i><sub>2</sub> only takes values on discrete levels, with a gap between 0 and 1680, like energy levels; and the mod-7 law forbids a zero unless <i>n</i> ≡ ±2 (mod 7), like a selection rule.

**A bridge between closed orbits and spectra.** The Selberg trace formula (1956) relates the lengths of the closed geodesics of a surface, such as the loop of length about 13.3 that the twins' axis draws on <i>X</i><sub>0</sub>(28), to the spectrum of that surface. Its counterpart in physics is the Gutzwiller trace formula (1971), which relates the classical periodic orbits of a system to its quantum energy levels. Our objects (closed geodesics, Eisenstein series, Hecke operators with eigenvalues 1 + <i>p</i><sup>3</sup>) live in this setting. Such a formula might help to control the size of <i>d</i><sub>2</sub> along the orbit; this has not been tried.

**Geodesics and toy black holes** (**interpretation**). In general relativity, a body in free fall follows a geodesic. The twins' loop is a closed geodesic of a surface of constant negative curvature, so it is the orbit of a free particle in a small two-dimensional curved universe. In gravity in 2+1 dimensions there are black holes, found by Bañados, Teitelboim and Zanelli (1992), that are built by folding anti-de Sitter space with one hyperbolic matrix; the circumference of the horizon is the translation length of that matrix. With <i>E</i><sup>2</sup> (orientation-preserving; <i>E</i> itself has determinant −1), this length is about 26.66, close to 8 log 28 (**computed**). But every class with <i>m</i> = 28, fertile or not, gives the same length: the geometry of the loop does not see what makes the twins different, and nothing in the physics of these black holes corresponds to the zeros of <i>d</i><sub>2</sub> today.

> **Question 7.** Can tools from physics, such as Farey-tail sums, holography or state counting, help with Question 1? Nothing suggests that the twins teach us anything about quantum gravity; the shared language is a source of tools, not a physical discovery.

## 5. A question about the method

This work was done by a person and AI systems, with each result marked as checked by Lean, proved in writing, computed, or conjectured, and with the negative results kept.

> **Question 6.** Can this kind of collaboration produce results that hold up under human review? **No human has reviewed this work yet.** Comments are welcome in an issue.

## Where to go next

- [The twins in the README](README.md#6-the-open-question-the-twins): a short explanation, with figures.
- [The synthesis](THEOREM.md#10-synthesis-and-what-we-deduce-from-it): the results and what we deduce from them.
- [The agents' notes](research/11-parallel-agents/README.md): every lead, including the ones that failed.
