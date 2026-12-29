/-
La suffisance, reformulée exactement.

Pour un ADN `h` (un mot), notons `M = ρ(h)K₀ − 1` et `e₁ = (1, 0)`.
* `corner_formula` : `J(g₁ ST) − u⁻¹ Σ(g₂) = u⁻¹ X₁₀`, avec `X = ρ(g₁)K₀ − ρ(g₂)`. Une coïncidence est donc exactement un coin nul.
* `dna_iff` : **`h` est l'ADN d'une coïncidence si et seulement si `M e₁` est un multiple de `ρ(g) e₁` pour un mot `g`**,
  c'est-à-dire du vecteur quantique de la fraction `g · ∞`. Alors `g₂ = g⁻¹`, `g₁ = g⁻¹ h`, et le multiple est `x̄`.
* `ML_conj` : changer d'ADN dans la même classe (`h ↦ g⁻¹ h g~`) conjugue `M` par `ρ(g)`.
Ainsi une classe donne des coïncidences si et seulement s'il existe deux fractions `c`, `c'` avec `M v_c` multiple de `v_c'`.
-/
import Seeds
namespace Obstruction
namespace Converse
open Matrix Golden F3 Heart Census Germination Palindrome Seeds

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

theorem UV : U * V = 1 := Units.mul_inv uL

theorem repm (x y : Word) : (rep uL (x * y)).1 = (rep uL x).1 * (rep uL y).1 := by
  rw [map_mul, Matrix.SpecialLinearGroup.coe_mul]

theorem repST : (rep uL (wS * wT)).1 = !![0, -V; U, 1] := by
  rw [map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S, rep_T]
  ext i j; fin_cases i <;> fin_cases j <;> simp [repS, repT, Matrix.mul_apply, Fin.sum_univ_two]

/-- **Une coïncidence, c'est exactement un coin nul.** -/
theorem corner_formula (g₁ g₂ : Word) : J (g₁ * (wS * wT)) - V * Sig g₂ = V * XL g₁ g₂ 1 0 := by
  rw [J_eq, repm, repST, Sig, XL, K0L]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_fin_one]
  ring

theorem coincidence_iff (g₁ g₂ : Word) : J (g₁ * (wS * wT)) = V * Sig g₂ ↔ XL g₁ g₂ 1 0 = 0 := by
  rw [← sub_eq_zero, corner_formula]
  constructor
  · intro h
    have := congrArg (fun z => U * z) h
    simpa [← mul_assoc, Units.mul_inv] using this
  · intro h; rw [h, mul_zero]

theorem rinvL (g : Word) : (rep uL g⁻¹).1 * (rep uL g).1 = 1 := by
  rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl

/-- **La suffisance, reformulée.** `h` est l'ADN d'une coïncidence si et seulement si `M e₁` est un multiple du vecteur quantique
`ρ(g) e₁` d'une fraction. -/
theorem dna_iff (h : Word) :
    (∃ g₁ g₂ : Word, g₂⁻¹ * g₁ = h ∧ J (g₁ * (wS * wT)) = V * Sig g₂) ↔
    ∃ (g : Word) (z : LP), ML h *ᵥ ![1, 0] = z • ((rep uL g).1 *ᵥ ![1, 0]) := by
  constructor
  · rintro ⟨g₁, g₂, rfl, hc⟩
    have c0 := (coincidence_iff g₁ g₂).mp hc
    refine ⟨g₂⁻¹, XL g₁ g₂ 0 0, ?_⟩
    have e : ML (g₂⁻¹ * g₁) = (rep uL g₂⁻¹).1 * XL g₁ g₂ := by
      rw [← G_ML, ← Matrix.mul_assoc, rinvL, Matrix.one_mul]
    rw [e, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_smul]
    congr 1
    ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two, c0]
  · rintro ⟨g, z, hz⟩
    refine ⟨g⁻¹ * h, g⁻¹, by group, ?_⟩
    rw [coincidence_iff, ← G_ML]
    have e : g⁻¹⁻¹ * (g⁻¹ * h) = h := by group
    rw [e]
    have k : ((rep uL g⁻¹).1 * ML h) *ᵥ ![1, 0] = z • ![1, 0] := by
      rw [← Matrix.mulVec_mulVec, hz, Matrix.mulVec_smul, Matrix.mulVec_mulVec, rinvL, Matrix.one_mulVec]
    have := congrFun k 1
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_two] using this

theorem til_K0L (w : Word) : (rep uL (tilW w)).1 * K0L = K0L * (rep uL w).1 := by
  refine Matrix.ext fun i j => alg_inj ?_
  have := congrFun (congrFun (til_K0 uK w) i) j
  simp only [Matrix.mul_apply, Fin.sum_univ_two, map_add, map_mul, rep_K] at this ⊢
  have k : ∀ a b, algebraMap LP KF (K0L a b) = K0 (uK : KF) a b := by
    intro a b
    have e : (uK⁻¹ : KF) = algebraMap LP KF V := by rw [← uK_inv_val, Units.val_inv_eq_inv_val]
    fin_cases a <;> fin_cases b <;> simp [K0L, K0, uK_val, e]
  simp only [k]; exact this

/-- **Changer d'ADN dans la classe** : `M(g⁻¹ h g~) = ρ(g)⁻¹ M(h) ρ(g)`. -/
theorem ML_conj (h g : Word) : ML (g⁻¹ * h * tilW g) = (rep uL g⁻¹).1 * ML h * (rep uL g).1 := by
  rw [ML, ML, repm, repm, Matrix.mul_assoc _ _ K0L, til_K0L, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one,
    rinvL]
  simp only [Matrix.mul_assoc]

end Converse
end Obstruction

#print axioms Obstruction.Converse.dna_iff
#print axioms Obstruction.Converse.ML_conj
