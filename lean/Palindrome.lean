/-
La condition nécessaire sur l'« ADN » d'une coïncidence.

Pour une coïncidence `J(A) = u⁻¹ Σ(B)`, avec `g₁ = A (ST)⁻¹`, `g₂ = B` et `h = g₂⁻¹ g₁` (l'ADN), le polynôme
`F = −δ² − tr(ρ(h) K₀)` s'écrit `x̄ · x`, où `x` est un polynôme de Laurent avec `x(1) = a − b`.
Preuve : `F` est le déterminant de `X = ρ(g₁)K₀ − ρ(g₂)` ; `X` est triangulaire (`X_corner`), et le miroir (`flip_X`)
donne `X₀₀ = x̄` quand `x = X₁₁`.
-/
import Germination
namespace Obstruction
namespace Palindrome
open Matrix Golden F3 Heart Census Germination

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- `K₀` sur les polynômes de Laurent. -/
noncomputable def K0L : Matrix (Fin 2) (Fin 2) LP := !![U - V, 1; 1, -(U - V)]
/-- `X` sur les polynômes de Laurent. -/
noncomputable def XL (g₁ g₂ : Word) : Matrix (Fin 2) (Fin 2) LP := (rep uL g₁).1 * K0L - (rep uL g₂).1

theorem XL_map (g₁ g₂ : Word) (v : KFˣ) (f : LP →+* KF) (hf : f U = v) (i j : Fin 2) :
    f (XL g₁ g₂ i j) = XX v g₁ g₂ i j := by
  have hv : (v : KF) ≠ 0 := v.ne_zero
  have hV : f V = (v : KF)⁻¹ := by
    have : f V * f U = 1 := by rw [← map_mul, Units.inv_mul, map_one]
    rw [hf] at this; exact eq_inv_of_mul_eq_one_left this
  fin_cases i <;> fin_cases j <;>
    simp [XL, XX, K0L, K0, Matrix.mul_apply, Fin.sum_univ_two, map_rep uL f v hf, hf, hV]

/-- La coïncidence donne : coin nul, et `X₀₀` est le miroir de `X₁₁`. -/
theorem XL_tri (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) :
    XL g₁ g₂ 1 0 = 0 ∧ XL g₁ g₂ 0 0 = NoteA.bar (XL g₁ g₂ 1 1) := by
  have fb : ((algebraMap LP KF).comp NoteA.bar) U = ((uK⁻¹ : KFˣ) : KF) := by
    rw [RingHom.comp_apply, NoteA.bar_U, ← uK_inv_val]
  have a := X_corner g₁ g₂ h uK (algebraMap LP KF) rfl
  have b := X_corner g₁ g₂ h uK⁻¹ ((algebraMap LP KF).comp NoteA.bar) fb
  have c0 : XL g₁ g₂ 1 0 = 0 := by
    apply alg_inj; rw [XL_map g₁ g₂ uK _ rfl, a, map_zero]
  refine ⟨c0, ?_⟩
  have f := congrFun (congrFun (flip_X uK g₁ g₂) 1) 0
  simp only [Fl, Matrix.mul_apply, Fin.sum_univ_two, a, b] at f
  simp at f
  have hd := dK
  have e : XX uK⁻¹ g₁ g₂ 1 1 = XX uK g₁ g₂ 0 0 := by
    have : ((uK : KF) - (uK : KF)⁻¹) * (XX uK⁻¹ g₁ g₂ 1 1 - XX uK g₁ g₂ 0 0) = 0 := by linear_combination f
    exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left hd)
  apply alg_inj
  rw [XL_map g₁ g₂ uK _ rfl, ← e, ← XL_map g₁ g₂ uK⁻¹ _ fb]; rfl

/-- `det X = −δ² − tr(ρ(g₂⁻¹ g₁) K₀)`. -/
theorem det_XL (g₁ g₂ : Word) :
    (XL g₁ g₂).det = -(U - V) ^ 2 - ((rep uL (g₂⁻¹ * g₁)).1 * K0L).trace := by
  have d1 := (rep uL g₁).2
  have d2 := (rep uL g₂).2
  have uv : U * V = 1 := Units.mul_inv uL
  rw [Matrix.det_fin_two] at d1 d2
  rw [map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_inv, XL, Matrix.det_fin_two]
  simp only [K0L, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two, Matrix.sub_apply,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one,
    Matrix.head_cons, Matrix.head_fin_const]
  linear_combination (-(U - V) ^ 2 - 1) * d1 + d2

/-- **La condition du palindrome.** Pour toute coïncidence, `F = −δ² − tr(ρ(h)K₀)` est `x̄ · x`, avec `x(1) = a − b`. -/
theorem palindrome (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) : ∃ x : LP,
    -(U - V) ^ 2 - ((rep uL (g₂⁻¹ * g₁)).1 * K0L).trace = NoteA.bar x * x ∧
    evL x = (m g₁).1 0 1 - (m g₂).1 0 0 := by
  obtain ⟨c0, c1⟩ := XL_tri g₁ g₂ h
  obtain ⟨x1, x2⟩ := X_one g₁ g₂ h
  refine ⟨XL g₁ g₂ 1 1, ?_, ?_⟩
  · rw [← det_XL, Matrix.det_fin_two, c0, ← c1]; ring
  · have : evL (XL g₁ g₂ 1 1) = (m g₁).1 1 0 - (m g₂).1 1 1 := by
      simp [XL, K0L, Matrix.mul_apply, Fin.sum_univ_two, ev_rep uL evL evL_u, evL_u, NoteA.evL_V]
    rw [this]; linarith

end Palindrome
end Obstruction

#print axioms Obstruction.Palindrome.palindrome
