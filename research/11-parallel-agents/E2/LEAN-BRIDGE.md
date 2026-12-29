# Pont Lean pour le théorème de parité de E2 (`E2Bridge.lean`)

29/12/2026. Rien n'est commité. Fichier : `E2Bridge.lean` (495 lignes), qui importe `Mirror` et `E2Parity`. Journal de compilation : `E2Bridge.txt`.

**Compilation** : exit 0, 0 erreur, aucun `sorryAx`, aucun `native_decide`. Les quatre théorèmes principaux dépendent des axiomes [propext, Classical.choice, Quot.sound]. Les deux `decide +kernel` (`core`, `core0`) tournent en quelques secondes, et le fichier entier compile en 30 s environ.

## Ce qui est démontré en Lean

Le « reste à faire » du §2 de `REPORT.md` est entièrement comblé : points 1 à 5.

1. **`R2`** : l'anneau 𝔽₂[x]/x³, codé par `Fin 8`, avec une instance `CommRing` dont les axiomes sont vérifiés par `decide`. On pose `uR = 1 + x` (une unité) et `c0 : R2 →+* ZMod 2`, le coefficient constant.
2. **`piR : ℤ[u^±] →+* R2`**, avec u ↦ 1 + x (`piR_U`, `piR_V`).
   - `c0_piR` : c0(π p) = p(1) mod 2.
3. **`rep_phi`** : ρ̄(w) = φ(m(w) mod 4) pour tout mot w, c'est-à-dire **la réduction de ρ modulo (2, (u−1)³) ne dépend que de la matrice entière mod 4**.
   - La table φ est celle de E2 (`E2.phi`).
   - Preuve par récurrence sur les mots (`FreeGroup.induction_on`). Les quatre pas S, T, S⁻¹, T⁻¹ sont vérifiés sur SL₂(ℤ/4) par `decide` (`genS`, `genT`, `genSi`, `genTi`).
   - Version dans ℤ[u^±] : `piR_rep` (π(ρ(w)ᵢⱼ) = φ(m w mod 4)ᵢⱼ).
4. **`piR_DL`** : π(DL h g g′) = `Fx`(coefficients de ρ̄(h), ρ̄(g)e₁, ρ̄(g′)e₁).
   - **`liftCol`** : φ(g)e₁ = uᵏ·φ(relevé canonique de g e₁)e₁. Cela ramène le noyau à 48 × 4 × 16 × 16 cas.
5. **`core`** (resp. **`core0`**) : noyau fini, énoncé directement sur `R2` et `ZMod 4`.
   - Pour toutes les données mod 4 de type involution (resp. de type non involution) qui vérifient les deux relations : D̄ = x² (resp. D̄ = 0).
   - `core_nonvacuous` vérifie que des données admissibles de type involution existent bien.
6. **Seconde relation** : Af′ = −μ f − (μ²+2) f′. Elle est dérivée dans la preuve, sur ℤ, par Cayley–Hamilton et la division par μ ≠ 0 (`linear_combination`).

## Énoncés finaux

On note E = m(h)·W, avec W = (0,1;1,0), f = m(g)e₁ et f′ = m(g′)e₁. Les hypothèses sont toutes sur des matrices entières :
- μ ≠ 0 ;
- tr E = −μ² ;
- (E − 1) f = μ f′.

```
theorem d2_odd  (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0) (htr : (m(h)·W).trace = -μ^2)
  (hinv : Ē ≠ 1 ∧ Ē * Ē = 1)      -- Ē = (m(h)·W) mod 2 (Matrix.map (Int.castRingHom (ZMod 2)))
  (hadm : (m(h)·W - 1) *ᵥ (m(g) e₁) = μ • (m(g') e₁))
  (Q : LP) (hQ : Mirror.DL h g g' = (U - 1)^2 * Q) : Odd (evL Q)
theorem d2_even ... (hinv : ¬(Ē ≠ 1 ∧ Ē * Ē = 1)) ... : Even (evL Q)
```

- **`d2_odd`** : si E mod 2 est une involution, alors d₂ = Q(1) est **impair**, donc non nul.
- **`d2_even`** : si E mod 2 n'est pas une involution (type neutre ou d'ordre 3), alors d₂ est **pair**.

## Limites (ce qui n'est pas en Lean)

- L'hypothèse μ ≠ 0 est nécessaire pour la division. Dans les classes étudiées, μ = m est non nul.
- Le lien entre « somme du mot paire » et « E mod 2 involution » (§1 de `REPORT.md`) n'est pas formalisé ici. L'énoncé Lean porte directement sur la matrice E.
- Le compagnon « 4 | d₂ pour une somme impaire » n'est pas formalisé : il demanderait ℤ/4[x]/x³ et SL₂(ℤ/8). Seule la parité (2 | d₂) l'est, via `d2_even`.
