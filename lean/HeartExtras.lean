/-
Note 58, compléments : (1) le cœur général (tout bloc `(C_J, C_K)` dont `Λ_C = S⁻¹(ρ(C_J)K₀ - ρ(C_K))`
est donné) ; (2) le défaut est `J(Lᵖ)` (type ∞) ou `u⁻¹ J(L⁻ᵖ)` (type 1/p) ; (3) `p = 1` : `Λ = ρ(T⁻¹)`,
donc toute paire `(g, T⁻¹ g)` est admissible (famille de type doré).
-/
import Heart
namespace Obstruction
namespace Heart
open Matrix Golden F3

section Field
variable {K : Type*} [Field K] (u : Kˣ)

/-- **Cœur général.** -/
theorem core_vec_gen (CJ CK g g' : Word) (Lm : Matrix (Fin 2) (Fin 2) K) (c : K)
    (hcore : (rep u wS⁻¹).1 * ((rep u CJ).1 * K0 (u : K) - (rep u CK).1) = Lm)
    (h : Lm *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = c • ((rep u g').1 *ᵥ ![1, 0])) :
    (rep u (g'⁻¹ * wS⁻¹ * CJ * tilW g * (wS * wT))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * c, 0] + (u : K)⁻¹ • ((rep u (g'⁻¹ * wS⁻¹ * CK * g)).1 *ᵥ ![1, 0]) := by
  have h1 : (rep u g'⁻¹).1 * (rep u g').1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have hA : (rep u (g'⁻¹ * wS⁻¹ * CJ * tilW g * (wS * wT))).1 = (rep u g'⁻¹).1 * (rep u wS⁻¹).1 * (rep u CJ).1 *
      (rep u (tilW g)).1 * (rep u (wS * wT)).1 := by simp only [rep_mul]
  have hB : (rep u (g'⁻¹ * wS⁻¹ * CK * g)).1 = (rep u g'⁻¹).1 * (rep u wS⁻¹).1 * (rep u CK).1 * (rep u g).1 := by
    simp only [rep_mul]
  rw [hA, hB, assemble _ _ _ _ _ _ _ _ _ _ _ _ c _ h1 (ST_w u) (til_K0 u g) hcore h]
  congr 1; ext i; fin_cases i <;> simp

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

/-- Défaut de type ∞ : `(ρ(Lᵖ) w₋)₂ = u⁻¹ · cst true` (c.-à-d. `J(Lᵖ) = τ̄`). -/
theorem defect_inf (p : ℤ) :
    ((rep u (wL p)).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)]) 1 = (u : K)⁻¹ * cst (u : K) ((u : K) ^ p) true := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [wL, rep_mul, map_inv, rep_Tz u hd, rep_S, repS_val, repSinv_val, Matrix.SpecialLinearGroup.coe_inv]
  simp only [zpow_neg, inv_inv]
  have hX : (u : K) ^ p ≠ 0 := zpow_ne_zero _ hu
  generalize (u : K) ^ p = X at hX ⊢
  simp [cst, rS, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply, adjugate_fin_two]
  field_simp; ring

/-- Défaut de type 1/p : `(ρ(L⁻ᵖ) w₋)₂ = cst false` (c.-à-d. `u⁻¹ J(L⁻ᵖ) = -u⁻¹ τ`). -/
theorem defect_cusp (p : ℤ) :
    ((rep u (wL (-p))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)]) 1 = cst (u : K) ((u : K) ^ p) false := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [wL, rep_mul, map_inv, rep_Tz u hd, rep_S, repS_val, repSinv_val, Matrix.SpecialLinearGroup.coe_inv]
  simp only [zpow_neg, inv_inv, neg_neg]
  have hX : (u : K) ^ p ≠ 0 := zpow_ne_zero _ hu
  generalize (u : K) ^ p = X at hX ⊢
  simp [cst, rS, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply, adjugate_fin_two]
  field_simp; ring

/-- `p = 1` : `Λ = ρ(T⁻¹)`. -/
theorem Lam_one : Lam (u : K) ((u : K) ^ (1 : ℤ)) = (rep u (wT ^ (-1 : ℤ))).1 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Lam] <;> field_simp <;> ring

/-- **p = 1, tout mot `g`** : `ρ(A(g, T⁻¹g)) w₋ = u⁻¹ e₁ + u⁻¹ ρ(B(g, T⁻¹g)) e₁`. -/
theorem golden_core_vec (g : Word) :
    (rep u (wA 1 g (wT ^ (-1 : ℤ) * g))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * 1, 0] + (u : K)⁻¹ • ((rep u (wB 1 g (wT ^ (-1 : ℤ) * g))).1 *ᵥ ![1, 0]) := by
  apply core_vec u hd 1 g _ 1
  rw [Lam_one u hd, rep_mul, ← Matrix.mulVec_mulVec, one_smul]

end Field

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **p = 1 dans ℤ[u,u⁻¹]**, pour tout mot `g`. -/
theorem golden_core (g : Word) : J (wA 1 g (wT ^ (-1 : ℤ) * g)) = V * Sig (wB 1 g (wT ^ (-1 : ℤ) * g)) :=
  (JSig_of_vec _ _ _ (golden_core_vec uK dK g)).1

/-- Le défaut de type ∞ est `J(Lᵖ)`, celui de type `1/p` est `u⁻¹ J(L⁻ᵖ)` (dans le corps des fractions). -/
theorem defect_J (p : ℤ) :
    algebraMap LP KF (J (wL p)) = (uK : KF)⁻¹ * cst (uK : KF) ((uK : KF) ^ p) true ∧
    algebraMap LP KF (V * J (wL (-p))) = (uK : KF)⁻¹ * cst (uK : KF) ((uK : KF) ^ p) false := by
  have e : ((uK⁻¹ : KFˣ) : KF) = (uK : KF)⁻¹ := Units.val_inv_eq_inv_val uK
  have h1 := defect_inf uK dK p
  have h2 := defect_cusp uK dK p
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at h1 h2
  constructor
  · rw [J_eq, map_add, map_mul, map_sub, rep_K, rep_K, ← uK_val, ← uK_inv_val, e]; linear_combination h1
  · rw [J_eq, map_mul, map_add, map_mul, map_sub, rep_K, rep_K, ← uK_val, ← uK_inv_val, e]
    linear_combination (uK : KF)⁻¹ * h2

end Heart
end Obstruction

#print axioms Obstruction.Heart.core_vec_gen
#print axioms Obstruction.Heart.defect_inf
#print axioms Obstruction.Heart.defect_cusp
#print axioms Obstruction.Heart.Lam_one
#print axioms Obstruction.Heart.golden_core
#print axioms Obstruction.Heart.defect_J
