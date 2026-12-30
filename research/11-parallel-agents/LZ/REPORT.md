# LZ — Le zéro double de `D` en `u = 1`, en Lean (fait 2 de l'agent C)

30/12/2026. Rien n'est commité. Fichier : `DoubleZero.lean` (196 lignes). Il importe `E2Bridge` (donc `Mirror`) et `Mathlib.RingTheory.Ideal.Quotient.Basic`. Journal de compilation : `DoubleZero.txt`. Script sympy qui a produit le cofacteur de `ε²` dans `alg` : `gen_alg.py`.

**Compilation** : exit 0, 0 erreur, aucun `sorry`, aucun `native_decide`. Il reste seulement des avertissements de linter (« tactic never executed », dans les `first | …`). Les quatre théorèmes dépendent des axiomes [propext, Classical.choice, Quot.sound]. Le fichier compile en environ 25 s.

## Énoncés

On note E = m(h)·W, avec W = (0,1;1,0), f = m(g)e₁ et f′ = m(g′)e₁. Les hypothèses sont celles de `E2Bridge.d2_odd`, sans la condition mod 2 :

```
theorem DL_double (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * Wm).trace = -μ ^ 2)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0])) :
    ∃ Q : LP, Mirror.DL h g g' = (U - 1) ^ 2 * Q

theorem DL_double_mirror ... (mêmes hypothèses) :
    ∃ Q, DL h g g' = (U - 1)^2 * Q ∧
      ∃ Q', DL h (h * tilW g * wS) (h * tilW g' * wS) = (U - 1)^2 * Q' ∧ evL Q' = -evL Q
```

Conséquence : avec les hypothèses de `d2_odd` et `d2_even`, l'hypothèse `hQ` est désormais **démontrée**, et non plus supposée. Le Q (unique, par `Mirror.factor_unique`) existe toujours.

## La preuve

1. **Pas de dérivée, pas de calcul de noyau.** On travaille dans le quotient `Rq = ℤ[u^±]/((u−1)²)` (`Iq`, `pq`). Le noyau de `pq` est par définition l'idéal ((u−1)²). La divisibilité découle donc de `pq D = 0`, via `Ideal.Quotient.eq_zero_iff_mem` et `Ideal.mem_span_singleton`.
   - On pose ε = u − 1 dans `Rq` (`ee`). On a ε² = 0 (`ee_sq`), u ↦ 1 + ε (`uq_val`) et u⁻¹ ↦ 1 − ε (`uq_inv`).
2. **Fait 1 de C (cobord), `rep_bar`** : dans `Rq`, ρ(w) = (1 − εS)·m(w)·(1 + εS) pour tout mot w.
   - La preuve est une récurrence sur le groupe libre : générateurs S et T, inverses via l'adjugée, et produit grâce à (1+εS)(1−εS) = 1.
3. **`pq_DL`** : l'image de `DL` s'écrit avec ρ_{u_q}. La preuve copie celle de `Mirror.DL_map`.
4. **`alg`** : une identité purement algébrique, valable dans tout anneau commutatif où ε² = 0. L'image de D vaut det(Af, f′) + ε·[det(Af₂, f′) + det(Af, f₂′)], avec A = E − 1.
   - Le terme constant est nul par la relation de partenaire.
   - Le cofacteur de ε² est donné explicitement, calculé par sympy (`gen_alg.py`). Lean le vérifie par `linear_combination`.
5. **Terme d'ordre 1 nul (fait 2 de C)**, démontré sur ℤ dans `DL_double` (`hG1`).
   - On multiplie par μ : μ·[…] est une combinaison explicite des relations det h = det g = det g′ = 1, de tr E = −μ² et de la relation de partenaire. Le point clé est det(E − 1) = μ².
   - On simplifie ensuite par μ ≠ 0 (`mul_left_cancel₀`).
6. `DL_double_mirror` combine `DL_double` avec `Mirror.mirror_d2`.

## Limites

- μ ≠ 0 est nécessaire pour la simplification, comme dans `E2Bridge`.
- Le cofacteur de ε² dans `alg` est un long polynôme produit par machine. Il est entièrement vérifié par Lean, mais il n'est pas lisible.
