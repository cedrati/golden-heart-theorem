/-
Des nœuds, pas seulement des dénominateurs.

Un dénominateur pair donne un entrelacs à deux composantes. Si la coïncidence de départ est un nœud (dénominateur `s` impair),
les rangs pairs de la famille ont encore un dénominateur impair, et une infinité de valeurs. Le dénominateur `|s|` est le
déterminant du nœud rationnel `s/(−a)`, un invariant (fait classique, hors Lean) : la famille contient donc une infinité de
nœuds rationnels deux à deux distincts, et une infinité de fractions distinctes.
-/
import Germination
namespace Obstruction
namespace Germination
open Matrix Golden F3 Heart Census

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **Germination pour les nœuds.** Si `s` est impair et `|s| > 2`, la coïncidence est le début d'une famille infinie de
coïncidences, toutes de dénominateur impair, avec une infinité de dénominateurs. -/
theorem every_coincidence_knots (A B : Word) (h : J A = V * Sig B) (hs : 2 < |(m B).1 1 0|) (ho : Odd ((m B).1 1 0)) :
    ∃ A' B' : ℕ → Word, A' 0 = A ∧ B' 0 = B ∧
      (∀ n, J (A' n) = V * Sig (B' n)) ∧ (∀ n, (m (A' n)).1 1 0 = (m (B' n)).1 1 0) ∧
      (∀ n, Odd ((m (B' n)).1 1 0)) ∧ (Set.range fun n => ((m (B' n)).1 1 0).natAbs).Infinite := by
  obtain ⟨g₁, rfl⟩ : ∃ g₁, A = g₁ * (wS * wT) := ⟨A * (wS * wT)⁻¹, by group⟩
  have hc : ∀ n : ℕ, J ((gQ g₁ B ^ n)⁻¹ * g₁ * tilW (gP g₁ B ^ n) * (wS * wT)) = V * Sig ((gQ g₁ B ^ n)⁻¹ * B * gP g₁ B ^ n) :=
    fun n => all_pairs g₁ B h (adm_pow g₁ B n)
  obtain ⟨α, hα⟩ := den_formula g₁ B h
  have hs0 : (m B).1 1 0 ≠ 0 := by intro h0; rw [h0] at hs; norm_num at hs
  have hm := ne_of_two_lt g₁ B h hs
  refine ⟨fun n => (gQ g₁ B ^ (2 * n))⁻¹ * g₁ * tilW (gP g₁ B ^ (2 * n)) * (wS * wT),
    fun n => (gQ g₁ B ^ (2 * n))⁻¹ * B * gP g₁ B ^ (2 * n), by simp, by simp, fun n => hc (2 * n), fun n => ?_, fun n => ?_, ?_⟩
  · have e := congrArg evL (hc (2 * n))
    rwa [NoteA.evL_J, map_mul evL, NoteA.evL_V, one_mul, Sig, ev_rep uL evL evL_u] at e
  · rw [hα (2 * n)]
    obtain ⟨k, hk⟩ := ho
    refine ⟨k + n * α - 2 * n ^ 2 * ((m g₁).1 0 1 - (m B).1 0 0) ^ 2 * (m B).1 1 0 ^ 3, ?_⟩
    rw [hk]; push_cast; ring
  · exact infinite_of_quadratic _ _ (2 * α) (4 * (((m g₁).1 0 1 - (m B).1 0 0) ^ 2 * (m B).1 1 0 ^ 3))
      (mul_ne_zero (by norm_num) (mul_ne_zero (pow_ne_zero _ hm) (pow_ne_zero _ hs0)))
      (fun n => by simp only []; rw [hα (2 * n)]; push_cast; ring)

end Germination
end Obstruction

#print axioms Obstruction.Germination.every_coincidence_knots
