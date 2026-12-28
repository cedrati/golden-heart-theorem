/- Congruence nécessaire pour toute coïncidence Jones / dénominateur quantique (note 57).
Même argument que `golden_converse` (Golden.lean), avec `b` quelconque à la place de `a - 1`. -/
import Golden
namespace Obstruction
namespace Golden
open Matrix
local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))
section Congruence
open LaurentPolynomial

/-- Si `J(w) = ± uᵏ Σ(w')`, de premières colonnes `(a, s)` et `(b, s)`, `s ≠ 0`, alors `s ∣ (a-b)ab + a + b`. -/
theorem js_congruence (s a b : ℤ) (hs : s ≠ 0) (w w' : Word)
    (hw : (m w).1 0 0 = a ∧ (m w).1 1 0 = s) (hw' : (m w').1 0 0 = b ∧ (m w').1 1 0 = s)
    (ε k : ℤ) (hε : ε = 1 ∨ ε = -1) (hJ : J w = (ε : LP) * T k * Sig w') : s ∣ (a - b) * a * b + a + b := by
  -- 1. le signe, en `u = 1`
  have h1 := congrArg evL hJ
  rw [NoteA.evL_J, map_mul, map_mul, map_intCast, NoteA.evL_T, Sig, ev_rep uL evL evL_u, hw.2, hw'.2] at h1
  have hε1 : ε = 1 := by
    rcases hε with h | h
    · exact h
    · exfalso; rw [h] at h1; apply hs; push_cast at h1; linarith
  subst hε1
  rw [Int.cast_one, one_mul] at hJ
  -- 2. la barre
  obtain ⟨P, hP, hPe⟩ := Tdiff k
  have eJ := NoteA.J_bar w
  have eC := Sig_bar w'
  have key : (U - V) * (rep uL w).1.trace
      = (U - V) * (-P * Sig w' + T (-k) * ((rep uL w').1 0 0 - (rep uL⁻¹ w').1 1 1)) := by
    rw [← eJ, hJ, map_mul, bar_T]
    linear_combination T (-k) * eC - Sig w' * hP
  have tr := mul_left_cancel₀ uL_ne key
  -- 3. en `u = 1` : la pente
  have h2 := congrArg evL tr
  rw [NoteA.evL_trace, map_add, map_mul, map_mul, map_neg, map_sub, hPe, NoteA.evL_T, Sig,
    ev_rep uL evL evL_u, ev_rep uL evL evL_u, ev_rep uL⁻¹ evL NoteA.evL_V, trace_fin_two, hw.1, hw'.1, hw'.2] at h2
  have D1 := det_e (m w)
  have D2 := det_e (m w')
  rw [hw.1, hw.2] at D1
  rw [hw'.1, hw'.2] at D2
  refine ⟨-b * (m w).1 0 1 - k * a * b - a * (m w').1 0 1, ?_⟩
  linear_combination a * b * h2 - b * D1 - a * D2

/-- Cas `b = a - 1` : on retrouve la condition dorée. -/
example (a : ℤ) : (a - (a - 1)) * a * (a - 1) + a + (a - 1) = a ^ 2 + a - 1 := by ring

end Congruence
end Golden
end Obstruction
#print axioms Obstruction.Golden.js_congruence
