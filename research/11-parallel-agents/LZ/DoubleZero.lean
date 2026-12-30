import E2Bridge
import Mathlib.RingTheory.Ideal.Quotient.Basic

/-!
# Le zéro double de `D` en `u = 1` (fait 2 de l'agent C)

On réduit `ℤ[u^±]` modulo l'idéal `((u − 1)²)` : dans le quotient `Rq`, on pose `ε = u − 1`, de sorte que `ε² = 0`.
Le fait 1 de l'agent C dit que la déformation d'ordre 1 de `ρ` est un cobord : modulo `ε²`,
`ρ(w) = (1 − εS) m(w) (1 + εS)` (`rep_bar`). On en déduit que l'image de `D` dans `Rq` est
`det(A f, f') + ε (det(A f₂, f') + det(A f, f₂'))` (`alg`), où `A = E − 1`. Le premier terme est nul par la relation
de partenaire, le second aussi (après multiplication par `μ` : `det A = μ²`). Donc `D ∈ ((u − 1)²)`.
-/

namespace Obstruction
namespace DoubleZero
open Matrix Golden

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))
local notation "Wm" => (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)

/-- L'idéal `((u − 1)²)` et le quotient `Rq = ℤ[u^±]/((u − 1)²)`. -/
noncomputable abbrev Iq : Ideal LP := Ideal.span {(U - 1) ^ 2}
abbrev Rq := LP ⧸ Iq

noncomputable abbrev pq : LP →+* Rq := Ideal.Quotient.mk Iq

/-- `ε = u − 1` dans `Rq`. -/
noncomputable def ee : Rq := pq U - 1

theorem ee_sq : ee ^ 2 = 0 := by
  unfold ee
  rw [← map_one pq, ← map_sub, ← map_pow, Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.subset_span rfl

noncomputable def uq : Rqˣ := Units.map (pq : LP →* Rq) uL

theorem pq_U : pq U = (uq : Rq) := rfl

theorem uq_val : (uq : Rq) = 1 + ee := by rw [← pq_U, ee]; ring

theorem uq_inv : ((uq⁻¹ : Rqˣ) : Rq) = 1 - ee := by
  have h : ((uq⁻¹ : Rqˣ) : Rq) * (uq : Rq) = 1 := Units.inv_mul uq
  rw [uq_val] at h
  linear_combination (1 - ee) * h + ((uq⁻¹ : Rqˣ) : Rq) * ee_sq

theorem pq_V : pq V = ((uq⁻¹ : Rqˣ) : Rq) := rfl

/-! ## Le fait 1 : `ρ ≡ (1 − εS) m (1 + εS)` modulo `ε²` -/

noncomputable def Cm : Matrix (Fin 2) (Fin 2) Rq := !![1, ee; -ee, 1]
noncomputable def Cp : Matrix (Fin 2) (Fin 2) Rq := !![1, -ee; ee, 1]

noncomputable def Mz (w : Word) : Matrix (Fin 2) (Fin 2) Rq := (m w).1.map (Int.castRingHom Rq)

theorem Cp_Cm : Cp * Cm = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Cp, Cm, Matrix.mul_apply, Fin.sum_univ_two] <;>
    first | ring1 | exact ee_sq | linear_combination ee_sq | linear_combination -ee_sq

theorem Cm_Cp : Cm * Cp = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Cp, Cm, Matrix.mul_apply, Fin.sum_univ_two] <;>
    first | ring1 | exact ee_sq | linear_combination ee_sq | linear_combination -ee_sq

theorem adj_Cm : Cm.adjugate = Cp := by
  rw [Matrix.adjugate_fin_two]; ext i j; fin_cases i <;> fin_cases j <;> simp [Cp, Cm]

theorem adj_Cp : Cp.adjugate = Cm := by
  rw [Matrix.adjugate_fin_two]; ext i j; fin_cases i <;> fin_cases j <;> simp [Cp, Cm]

theorem rep_bar (w : Word) : (rep uq w).1 = Cm * Mz w * Cp := by
  induction w using FreeGroup.induction_on with
  | one => simp [Mz, Matrix.map_one, Cm_Cp]
  | of b =>
    cases b
    · have e1 : m (FreeGroup.of false) = matS := m_S
      have e2 : rep uq (FreeGroup.of false) = rep uq wS := rfl
      rw [e2, rep_S, Mz, e1]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [repS, matS, Cp, Cm, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct] <;>
        first | ring1 | exact ee_sq | linear_combination ee_sq | linear_combination -ee_sq
    · have e1 : m (FreeGroup.of true) = matT := m_T
      have e2 : rep uq (FreeGroup.of true) = rep uq wT := rfl
      rw [e2, rep_T, Mz, e1]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [repT, matT, Cp, Cm, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct, uq_val, uq_inv] <;>
        first | ring1 | exact ee_sq | linear_combination ee_sq | linear_combination -ee_sq
  | inv_of b hb =>
    have hM : Mz (FreeGroup.of b)⁻¹ = (Mz (FreeGroup.of b)).adjugate := by
      unfold Mz; rw [map_inv, Matrix.SpecialLinearGroup.coe_inv]
      simpa [RingHom.mapMatrix_apply] using (Int.castRingHom Rq).map_adjugate (m (FreeGroup.of b)).1
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, hb, hM, Matrix.adjugate_mul_distrib, Matrix.adjugate_mul_distrib,
      adj_Cm, adj_Cp]
    simp only [Matrix.mul_assoc]
  | mul x y hx hy =>
    rw [map_mul, Matrix.SpecialLinearGroup.coe_mul, hx, hy, Mz, Mz, Mz, map_mul,
      Matrix.SpecialLinearGroup.coe_mul, Matrix.map_mul]
    calc Cm * (m x).1.map (Int.castRingHom Rq) * Cp * (Cm * (m y).1.map (Int.castRingHom Rq) * Cp)
        = Cm * (m x).1.map (Int.castRingHom Rq) * (Cp * Cm) * (m y).1.map (Int.castRingHom Rq) * Cp := by
          simp only [Matrix.mul_assoc]
      _ = _ := by rw [Cp_Cm, Matrix.mul_one]; simp only [Matrix.mul_assoc]

/-! ## L'image de `D` dans `Rq` -/

/-- `D` calculé avec `ρ_{u_q}` et `K₀(u_q)`. -/
noncomputable def Dq (h g g' : Word) : Rq :=
  (((rep uq h).1 * !![(uq : Rq) - ((uq⁻¹ : Rqˣ) : Rq), 1; 1, -((uq : Rq) - ((uq⁻¹ : Rqˣ) : Rq))] - 1) *ᵥ
      ((rep uq g).1 *ᵥ ![1, 0])) 0 * ((rep uq g').1 *ᵥ ![1, 0]) 1
  - (((rep uq h).1 * !![(uq : Rq) - ((uq⁻¹ : Rqˣ) : Rq), 1; 1, -((uq : Rq) - ((uq⁻¹ : Rqˣ) : Rq))] - 1) *ᵥ
      ((rep uq g).1 *ᵥ ![1, 0])) 1 * ((rep uq g').1 *ᵥ ![1, 0]) 0

theorem pq_DL (h g g' : Word) : pq (Mirror.DL h g g') = Dq h g g' := by
  simp only [Mirror.DL, Dq, Seeds.ML, Palindrome.K0L, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.sub_apply, Matrix.one_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, if_true, if_false,
    map_sub, map_mul, map_add, map_one, map_zero, map_neg, pq_U, pq_V, Golden.map_rep uL pq uq rfl]
  simp

/-- L'identité algébrique, dans un anneau commutatif quelconque où `ε² = 0`. -/
theorem alg {R : Type*} [CommRing R] (e μ h00 h01 h10 h11 g00 g01 g10 g11 k00 k01 k10 k11 : R) (he : e ^ 2 = 0)
    (r1 : (h01 - 1) * g00 + h00 * g10 = μ * k00) (r2 : h11 * g00 + (h10 - 1) * g10 = μ * k10)
    (hG1 : ((h01 - 1) * g01 + h00 * g11) * k10 - (h11 * g01 + (h10 - 1) * g11) * k00
      + (((h01 - 1) * g00 + h00 * g10) * k11 - (h11 * g00 + (h10 - 1) * g10) * k01) = 0) :
    (((!![1, e; -e, 1] * !![h00, h01; h10, h11] * !![1, -e; e, 1]) * !![(1 + e) - (1 - e), 1; 1, -((1 + e) - (1 - e))] - 1) *ᵥ
      ((!![1, e; -e, 1] * !![g00, g01; g10, g11] * !![1, -e; e, 1]) *ᵥ ![1, 0])) 0
      * ((!![1, e; -e, 1] * !![k00, k01; k10, k11] * !![1, -e; e, 1]) *ᵥ ![1, 0]) 1
    - (((!![1, e; -e, 1] * !![h00, h01; h10, h11] * !![1, -e; e, 1]) * !![(1 + e) - (1 - e), 1; 1, -((1 + e) - (1 - e))] - 1) *ᵥ
      ((!![1, e; -e, 1] * !![g00, g01; g10, g11] * !![1, -e; e, 1]) *ᵥ ![1, 0])) 1
      * ((!![1, e; -e, 1] * !![k00, k01; k10, k11] * !![1, -e; e, 1]) *ᵥ ![1, 0]) 0 = 0 := by
  simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply, Matrix.sub_apply, Matrix.one_apply,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, if_true, if_false]
  simp
  linear_combination k10 * r1 - k00 * r2 + e * hG1 + (-2*e^5*g01*h00*k11 + 2*e^5*g01*h10*k01 + 2*e^5*g11*h01*k11 - 2*e^5*g11*h11*k01 - 2*e^4*g00*h00*k11 + 2*e^4*g00*h10*k01 - 2*e^4*g01*h00*k10 + 3*e^4*g01*h01*k11 + 2*e^4*g01*h10*k00 - 3*e^4*g01*h11*k01 + 2*e^4*g10*h01*k11 - 2*e^4*g10*h11*k01 + 3*e^4*g11*h00*k11 + 2*e^4*g11*h01*k10 - 3*e^4*g11*h10*k01 - 2*e^4*g11*h11*k00 - 2*e^3*g00*h00*k10 + 3*e^3*g00*h01*k11 + 2*e^3*g00*h10*k00 - 3*e^3*g00*h11*k01 - 2*e^3*g01*h00*k11 + 3*e^3*g01*h01*k10 + 2*e^3*g01*h10*k01 - 3*e^3*g01*h11*k00 + 3*e^3*g10*h00*k11 + 2*e^3*g10*h01*k10 - 3*e^3*g10*h10*k01 - 2*e^3*g10*h11*k00 + 3*e^3*g11*h00*k10 + 2*e^3*g11*h01*k11 - 3*e^3*g11*h10*k00 - 2*e^3*g11*h11*k01 - 2*e^2*g00*h00*k11 + 3*e^2*g00*h01*k10 + 2*e^2*g00*h10*k01 - 3*e^2*g00*h11*k00 - 2*e^2*g01*h00*k10 + 4*e^2*g01*h01*k11 + 2*e^2*g01*h10*k00 - 4*e^2*g01*h11*k01 - e^2*g01*k11 + 3*e^2*g10*h00*k10 + 2*e^2*g10*h01*k11 - 3*e^2*g10*h10*k00 - 2*e^2*g10*h11*k01 + 4*e^2*g11*h00*k11 + 2*e^2*g11*h01*k10 - 4*e^2*g11*h10*k01 - 2*e^2*g11*h11*k00 + e^2*g11*k01 - 2*e*g00*h00*k10 + 4*e*g00*h01*k11 + 2*e*g00*h10*k00 - 4*e*g00*h11*k01 - e*g00*k11 + 4*e*g01*h01*k10 - 4*e*g01*h11*k00 - e*g01*k10 + 4*e*g10*h00*k11 + 2*e*g10*h01*k10 - 4*e*g10*h10*k01 - 2*e*g10*h11*k00 + e*g10*k01 + 4*e*g11*h00*k10 - 4*e*g11*h10*k00 + e*g11*k00 + 4*g00*h01*k10 - 4*g00*h11*k00 - g00*k10 + g01*h01*k11 - g01*h11*k01 - g01*k11 + 4*g10*h00*k10 - 4*g10*h10*k00 + g10*k00 + g11*h00*k11 - g11*h10*k01 + g11*k01) * he

/-! ## Le zéro double -/

/-- **Le zéro double (fait 2 de l'agent C).** Soit `h` un ADN, `E = m(h) W`, `μ ≠ 0` avec `tr E = −μ²`, et `(g, g')`
tels que `(E − 1) m(g) e₁ = μ m(g') e₁`. Alors `D = DL h g g'` est divisible par `(u − 1)²` dans `ℤ[u^±]`. -/
theorem DL_double (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * Wm).trace = -μ ^ 2)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0])) :
    ∃ Q : LP, Mirror.DL h g g' = (U - 1) ^ 2 * Q := by
  set H := (m h).1 with hH
  set G := (m g).1 with hG
  set G' := (m g').1 with hG'
  have hE : H * Wm = !![H 0 1, H 0 0; H 1 1, H 1 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  have hdet : H 0 0 * H 1 1 - H 0 1 * H 1 0 = 1 := by have := (m h).2; rwa [Matrix.det_fin_two] at this
  have hdg : G 0 0 * G 1 1 - G 0 1 * G 1 0 = 1 := by have := (m g).2; rwa [Matrix.det_fin_two] at this
  have hdg' : G' 0 0 * G' 1 1 - G' 0 1 * G' 1 0 = 1 := by have := (m g').2; rwa [Matrix.det_fin_two] at this
  have htr' : H 0 1 + H 1 0 = -μ ^ 2 := by rw [hE, Matrix.trace_fin_two] at htr; simpa using htr
  rw [hE] at hadm
  have e1 : (H 0 1 - 1) * G 0 0 + H 0 0 * G 1 0 = μ * G' 0 0 := by
    have := congrFun hadm 0
    simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at this; linear_combination this
  have e2 : H 1 1 * G 0 0 + (H 1 0 - 1) * G 1 0 = μ * G' 1 0 := by
    have := congrFun hadm 1
    simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at this; linear_combination this
  -- le terme d'ordre 1 est nul (on multiplie par μ : det(E − 1) = μ²)
  have hG1 : ((H 0 1 - 1) * G 0 1 + H 0 0 * G 1 1) * G' 1 0 - (H 1 1 * G 0 1 + (H 1 0 - 1) * G 1 1) * G' 0 0
      + (((H 0 1 - 1) * G 0 0 + H 0 0 * G 1 0) * G' 1 1 - (H 1 1 * G 0 0 + (H 1 0 - 1) * G 1 0) * G' 0 1) = 0 := by
    apply mul_left_cancel₀ hμ
    linear_combination ((H 1 1 * G 0 1 + (H 1 0 - 1) * G 1 1) + μ * G' 1 1) * e1
      + (-((H 0 1 - 1) * G 0 1 + H 0 0 * G 1 1) - μ * G' 0 1) * e2
      - ((H 0 1 - 1) * (H 1 0 - 1) - H 0 0 * H 1 1) * hdg + μ ^ 2 * hdg' + hdet + htr'
  have c1 := congrArg (Int.cast : ℤ → Rq) e1
  have c2 := congrArg (Int.cast : ℤ → Rq) e2
  have cG1 := congrArg (Int.cast : ℤ → Rq) hG1
  push_cast at c1 c2 cG1
  have hD : pq (Mirror.DL h g g') = 0 := by
    rw [pq_DL, Dq, rep_bar, rep_bar, rep_bar, uq_val, uq_inv, Cm, Cp,
      Matrix.eta_fin_two (Mz h), Matrix.eta_fin_two (Mz g), Matrix.eta_fin_two (Mz g')]
    simp only [Mz, Matrix.map_apply, eq_intCast, ← hH, ← hG, ← hG']
    exact alg ee (μ : Rq) _ _ _ _ _ _ _ _ _ _ _ _ ee_sq c1 c2 cG1
  rw [Ideal.Quotient.eq_zero_iff_mem, Ideal.mem_span_singleton] at hD
  exact hD

/-- **Version inconditionnelle, avec le miroir.** Sous les mêmes hypothèses, `D_c = (u − 1)² Q`, et le miroir
`D_{E·c}` s'écrit `(u − 1)² Q'` avec `Q'(1) = −Q(1)`. -/
theorem DL_double_mirror (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * Wm).trace = -μ ^ 2)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0])) :
    ∃ Q : LP, Mirror.DL h g g' = (U - 1) ^ 2 * Q ∧
      ∃ Q' : LP, Mirror.DL h (h * Heart.tilW g * wS) (h * Heart.tilW g' * wS) = (U - 1) ^ 2 * Q' ∧
        evL Q' = -evL Q := by
  obtain ⟨Q, hQ⟩ := DL_double h g g' μ hμ htr hadm
  exact ⟨Q, hQ, Mirror.mirror_d2 h g g' Q hQ⟩

end DoubleZero
end Obstruction

#print axioms Obstruction.DoubleZero.rep_bar
#print axioms Obstruction.DoubleZero.alg
#print axioms Obstruction.DoubleZero.DL_double
#print axioms Obstruction.DoubleZero.DL_double_mirror
