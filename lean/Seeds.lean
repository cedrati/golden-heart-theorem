/-
La seconde condition sur l'« ADN » d'une coïncidence : l'idéal.

Avec `g₁ = A (ST)⁻¹`, `g₂ = B`, `h = g₂⁻¹ g₁`, la matrice `M = ρ(h)K₀ − 1` ne dépend que de l'ADN. Pour une coïncidence,
`ρ(g₂) M = X = (x̄, ω; 0, x)`, avec `δ ω = x̄ − x`. Comme `ρ(g₂)` est inversible, les coefficients de `M` et ceux de `X`
engendrent le même idéal de `ℤ[u, u⁻¹]` :

  `(M₀₀, M₀₁, M₁₀, M₁₁) = (x̄, ω, x)`,  et  `det M = x̄ x`.
-/
import Palindrome
namespace Obstruction
namespace Seeds
open Matrix Golden F3 Heart Census Germination Palindrome

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- L'idéal engendré par les quatre coefficients d'une matrice. -/
noncomputable def content (M : Matrix (Fin 2) (Fin 2) LP) : Ideal LP := Ideal.span {M 0 0, M 0 1, M 1 0, M 1 1}

theorem content_mul_le (G M : Matrix (Fin 2) (Fin 2) LP) : content (G * M) ≤ content M := by
  have h : ∀ i j, M i j ∈ content M := by
    intro i j; apply Ideal.subset_span; fin_cases i <;> fin_cases j <;> simp
  have k : ∀ i j, (G * M) i j ∈ content M := by
    intro i j; rw [Matrix.mul_apply, Fin.sum_univ_two]
    exact Ideal.add_mem _ (Ideal.mul_mem_left _ _ (h _ _)) (Ideal.mul_mem_left _ _ (h _ _))
  rw [content, Ideal.span_le]
  intro y hy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
  rcases hy with rfl | rfl | rfl | rfl <;> exact k _ _

/-- La matrice de l'ADN. -/
noncomputable def ML (h : Word) : Matrix (Fin 2) (Fin 2) LP := (rep uL h).1 * K0L - 1

theorem G_ML (g₁ g₂ : Word) : (rep uL g₂).1 * ML (g₂⁻¹ * g₁) = XL g₁ g₂ := by
  have e : (rep uL g₂).1 * (rep uL (g₂⁻¹ * g₁)).1 = (rep uL g₁).1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel_left]
  rw [ML, Matrix.mul_sub, Matrix.mul_one, ← Matrix.mul_assoc, e, XL]

theorem content_eq (g₁ g₂ : Word) : content (ML (g₂⁻¹ * g₁)) = content (XL g₁ g₂) := by
  apply le_antisymm
  · have e : ML (g₂⁻¹ * g₁) = (rep uL g₂⁻¹).1 * XL g₁ g₂ := by
      have i : (rep uL g₂⁻¹).1 * (rep uL g₂).1 = 1 := by
        rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
      rw [← G_ML, ← Matrix.mul_assoc, i, Matrix.one_mul]
    rw [e]; exact content_mul_le _ _
  · rw [← G_ML]; exact content_mul_le _ _

/-- **Les deux conditions nécessaires.** Pour toute coïncidence, il existe `x` et `ω` dans `ℤ[u, u⁻¹]` avec
`δ ω = x̄ − x`, `det M = x̄ x`, `(coefficients de M) = (x̄, ω, x)` et `x(1) = a − b`. -/
theorem two_conditions (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) : ∃ x ω : LP,
    (U - V) * ω = NoteA.bar x - x ∧
    -(U - V) ^ 2 - ((rep uL (g₂⁻¹ * g₁)).1 * K0L).trace = NoteA.bar x * x ∧
    content (ML (g₂⁻¹ * g₁)) = Ideal.span {NoteA.bar x, ω, x} ∧
    evL x = (m g₁).1 0 1 - (m g₂).1 0 0 := by
  obtain ⟨c0, c1⟩ := XL_tri g₁ g₂ h
  obtain ⟨x1, x2⟩ := X_one g₁ g₂ h
  obtain ⟨-, b⟩ := coincidence_comm g₁ g₂ h
  refine ⟨XL g₁ g₂ 1 1, XL g₁ g₂ 0 1, ?_, ?_, ?_, ?_⟩
  · apply alg_inj
    rw [← c1, map_mul, map_sub, map_sub, XL_map g₁ g₂ uK _ rfl, XL_map g₁ g₂ uK _ rfl, XL_map g₁ g₂ uK _ rfl, b,
      ← uK_val, ← uK_inv_val, Units.val_inv_eq_inv_val]
  · rw [← det_XL, Matrix.det_fin_two, c0, ← c1]; ring
  · rw [content_eq, content, c0, ← c1]
    apply le_antisymm <;> rw [Ideal.span_le] <;> intro y hy <;>
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    · rcases hy with rfl | rfl | rfl | rfl
      · exact Ideal.subset_span (by simp)
      · exact Ideal.subset_span (by simp)
      · exact Ideal.zero_mem _
      · exact Ideal.subset_span (by simp)
    · rcases hy with rfl | rfl | rfl <;> exact Ideal.subset_span (by simp)
  · have : evL (XL g₁ g₂ 1 1) = (m g₁).1 1 0 - (m g₂).1 1 1 := by
      simp [XL, K0L, Matrix.mul_apply, Fin.sum_univ_two, ev_rep uL evL evL_u, evL_u, NoteA.evL_V]
    rw [this]; linarith

end Seeds
end Obstruction

#print axioms Obstruction.Seeds.two_conditions
