/-
# Les énoncés, à lire en premier

Ce fichier ne démontre rien de nouveau. Il **réécrit en clair** les définitions de base et les énoncés principaux du
projet, et Lean vérifie que chacun est exactement l'énoncé démontré ailleurs (chaque `example` est fermé par le
théorème correspondant, sans autre argument). Un relecteur peut donc auditer le projet en lisant ce seul fichier :
si les définitions ci-dessous disent bien ce qu'elles prétendent, les théorèmes aussi.

Ce que Lean **ne** vérifie **pas**, et qui est cité : l'identification de `J w` avec le polynôme de Jones du nœud
rationnel `s/(−a)`, à une unité et un changement de variable près (Lawrence–Rosenstein, Théorème 4.2), et
l'identification de `|s|` avec le déterminant du nœud (classique).
-/
import EveryFamily
import Knots
import QRational
import E2Bridge
import DoubleZero
import L7Mod7

namespace Obstruction
namespace Statements
open Matrix Golden F3 Heart Census Germination Converse Palindrome Seeds

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-! ## 1. Les définitions -/

/-- Les mots : le groupe libre sur deux lettres `S` et `T`. -/
example : Word = FreeGroup Bool := rfl
example : wS = FreeGroup.of false := rfl
example : wT = FreeGroup.of true := rfl

/-- La variable : `u` est l'indéterminée de `ℤ[u, 1/u]`. -/
example : U = LaurentPolynomial.T 1 := rfl

/-- La représentation : `ρ(S) = (0, −1 ; 1, 0)` et `ρ(T) = (u, 1 ; 0, 1/u)`. -/
example : (rep uL wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; rfl
example : (rep uL wT).1 = !![U, 1; 0, V] := by rw [rep_T]; rfl

/-- `J(w) = tr ρ(wT) − u tr ρ(w)` (le polynôme de Jones, voir l'en-tête) et `Σ(w)` = coin inférieur gauche de `ρ(w)`. -/
example (w : Word) : J w = (rep uL (w * wT)).1.trace - U * (rep uL w).1.trace := rfl
example (w : Word) : Sig w = (rep uL w).1 1 0 := rfl

/-- La matrice entière d'un mot (en `u = 1`), dont le coin inférieur gauche est le dénominateur `s`. -/
example : (m wS).1 = !![0, -1; 1, 0] := by simp [m, wS]; rfl
example : (m wT).1 = !![1, 1; 0, 1] := by simp [m, wT]; rfl

/-! ## 2. Le théorème du cœur (§2) : des coïncidences explicites -/

example (p : ℤ) {b : Bool} {g g' : Word} (hA : Adm p b g g') : J (wA p g g') = V * Sig (wB p g g') :=
  (core_laurent p hA).1

/-! ## 3. La germination (§8) : toute coïncidence commence une famille infinie -/

example (A B : Word) : Family A B ↔ ∃ A' B' : ℕ → Word, A' 0 = A ∧ B' 0 = B ∧
    (∀ n, J (A' n) = V * Sig (B' n)) ∧ (∀ n, (m (A' n)).1 1 0 = (m (B' n)).1 1 0) ∧
    (Set.range fun n => ((m (B' n)).1 1 0).natAbs).Infinite := Iff.rfl

example (A B : Word) (h : J A = V * Sig B) (hs : 2 < |(m B).1 1 0|) : Family A B :=
  every_coincidence A B h hs

example (A B : Word) (h : J A = V * Sig B) (hs : 2 < |(m B).1 1 0|) (ho : Odd ((m B).1 1 0)) :
    ∃ A' B' : ℕ → Word, A' 0 = A ∧ B' 0 = B ∧
      (∀ n, J (A' n) = V * Sig (B' n)) ∧ (∀ n, (m (A' n)).1 1 0 = (m (B' n)).1 1 0) ∧
      (∀ n, Odd ((m (B' n)).1 1 0)) ∧ (Set.range fun n => ((m (B' n)).1 1 0).natAbs).Infinite :=
  every_coincidence_knots A B h hs ho

/-- Les tables : 767 + 741 coïncidences, chacune le début d'une famille infinie (vérifié par calcul certifié). -/
example : ∀ D ∈ table3000, HasFamily D.s D.a D.b := table3000_families
example : ∀ D ∈ table30000, HasFamily D.s D.a D.b := table30000_families

/-! ## 4. La forme exacte de la question (§9) -/

/-- Un ADN `h` donne une coïncidence si et seulement si `M e₁` est un multiple d'un vecteur quantique,
avec `M = ρ(h) K₀ − 1`, `K₀ = (u − 1/u, 1 ; 1, −(u − 1/u))`. -/
example (h : Word) : ML h = (rep uL h).1 * !![U - V, 1; 1, -(U - V)] - 1 := rfl
example (h : Word) :
    (∃ g₁ g₂ : Word, g₂⁻¹ * g₁ = h ∧ J (g₁ * (wS * wT)) = V * Sig g₂) ↔
    ∃ (g : Word) (z : LP), ML h *ᵥ ![1, 0] = z • ((rep uL g).1 *ᵥ ![1, 0]) := dna_iff h

/-! ## 5. Le miroir et le coefficient `d₂` (§9) -/

/-- `D(h; g, g') = det(M v_g, v_{g'})` avec `v_g = ρ(g) e₁`. -/
example (h g g' : Word) : Mirror.DL h g g' =
    (ML h *ᵥ ((rep uL g).1 *ᵥ ![1, 0])) 0 * ((rep uL g').1 *ᵥ ![1, 0]) 1
      - (ML h *ᵥ ((rep uL g).1 *ᵥ ![1, 0])) 1 * ((rep uL g').1 *ᵥ ![1, 0]) 0 := rfl

/-- Le miroir : remplacer `(c, c')` par `(E·c, E·c')`, `E = hW`, change `D(u)` en `−D(1/u)`. -/
example (h g g' : Word) : Mirror.DL h (h * tilW g * wS) (h * tilW g' * wS) = -NoteA.bar (Mirror.DL h g g') :=
  Mirror.mirror_DL h g g'

/-- Le coefficient `d₂ = Q(1)` de `D = (u − 1)² Q` change seulement de signe. -/
example (h g g' : Word) (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) :
    ∃ Q' : LP, Mirror.DL h (h * tilW g * wS) (h * tilW g' * wS) = (U - 1) ^ 2 * Q' ∧ evL Q' = -evL Q :=
  Mirror.mirror_d2 h g g' Q hQ

/-! ## 6. Le pont avec les rationnels quantiques de Morier-Genoud–Ovsienko -/

/-- `lamQ g • (Cq ρ_u(g)) = M_q(g) Cq`, avec `q = u²`, `Cq = diag(1, u)`, `M_q(S) = (0, −1 ; q, 0)`,
`M_q(T) = (q, 1 ; 0, 1)` : le vecteur `ρ(g) e₁` donne le rationnel quantique `[g·∞]_q = v₀ / (u v₁)`. -/
example {K : Type*} [Field K] (u : Kˣ) : (QRational.Tq u : Matrix (Fin 2) (Fin 2) K) = !![(u : K) ^ 2, 1; 0, 1] := rfl
example {K : Type*} [Field K] (u : Kˣ) : (QRational.Sq u : Matrix (Fin 2) (Fin 2) K) = !![0, -1; (u : K) ^ 2, 0] := rfl
example {K : Type*} [Field K] (u : Kˣ) (w : Word) :
    ((QRational.lamQ u w : Kˣ) : K) • (QRational.Cq u * (rep u w).1)
      = ((QRational.Mq u w : (Matrix (Fin 2) (Fin 2) K)ˣ) : Matrix _ _ K) * QRational.Cq u :=
  QRational.conj_rep u w

/-! ## 7. La parité : somme du mot paire ⇒ `d₂` impair -/

/-- Si `E = m(h) W` est une involution modulo 2 (cas « somme du mot paire »), avec `tr E = −μ²` et `c'` le partenaire
de `c` (`(E − 1) v_c = μ v_{c'}` sur les matrices entières), alors `d₂ = Q(1)` est impair, donc jamais nul. -/
example (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)).trace = -μ ^ 2)
    (hinv : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)).map (Int.castRingHom (ZMod 2)) ≠ 1 ∧
      ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)).map (Int.castRingHom (ZMod 2)) * ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)).map (Int.castRingHom (ZMod 2)) = 1)
    (hadm : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) : Odd (evL Q) :=
  E2Bridge.d2_odd h g g' μ hμ htr hinv hadm Q hQ

/-! ## 8. Le zéro double, sans hypothèse -/

/-- Pour tout couple partenaire (`(E − 1) v_c = μ v_{c'}`, `tr E = −μ²`), `D` est divisible par `(u − 1)²`, et le
coefficient `d₂ = Q(1)` change de signe par le miroir de `E`. -/
example (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)).trace = -μ ^ 2)
    (hadm : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0])) :
    ∃ Q : LP, Mirror.DL h g g' = (U - 1) ^ 2 * Q ∧
      ∃ Q' : LP, Mirror.DL h (h * tilW g * wS) (h * tilW g' * wS) = (U - 1) ^ 2 * Q' ∧ evL Q' = -evL Q :=
  DoubleZero.DL_double_mirror h g g' μ hμ htr hadm

/-! ## 9. La loi modulo 7 des jumelles -/

/-- Pour la classe ouverte `(1,9,11,2,2)` (`E = (−575, −232; −518, −209)`, `m = 28`) : si `n = det(f', f)` n'est pas
congru à `±2` modulo 7, alors `d₂ = Q(1) ≠ 0`. (La factorisation `D = (u − 1)² Q` existe toujours, section 8.) -/
example (h g g' : Word) (hE : (m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) = !![-575, -232; -518, -209])
    (hadm : ((m h).1 * (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q)
    (hn : ¬ ((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 ≡ 2 [ZMOD 7]))
    (hn' : ¬ ((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 ≡ -2 [ZMOD 7])) : evL Q ≠ 0 :=
  L7.d2_ne_zero_of_mod7 h g g' hE hadm Q hQ hn hn'

end Statements
end Obstruction
