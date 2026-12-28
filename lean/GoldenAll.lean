/- Note 59 : le cas p = 1 du théorème du cœur donne TOUTE la famille dorée. -/
import HeartExtras
namespace Obstruction
namespace Heart
open Matrix Golden

/-- Dans le groupe libre : `g~ = S · ḡ · S⁻¹`. -/
theorem tilW_bar (g : Word) : tilW g = wS * barW g * wS⁻¹ := by
  have h : tilW = (MulAut.conj wS).toMonoidHom.comp barW := by
    apply FreeGroup.ext_hom; intro b
    cases b <;> simp [tilW, barW_of, wS, wT, MulAut.conj_apply]
  rw [h]; simp [MulAut.conj_apply]

/-- `A(g, T⁻¹g) T⁻¹` a même matrice que la conjuguée tordue `twist (g⁻¹ T⁻¹ S)`. -/
theorem wA_one (g : Word) :
    m (wA 1 g (wT ^ (-1 : ℤ) * g) * wT⁻¹) = m (twist (g⁻¹ * (wT⁻¹ * wS))) := by
  have key : m (wT * wS⁻¹ * wT * wS) = m (wT⁻¹ * wS * wU * (barW (wT⁻¹ * wS))⁻¹) := by
    have b1 : barW wT = wT⁻¹ := barW_of true
    have b2 : barW wS = wS⁻¹ := barW_of false
    rw [map_mul barW, map_inv barW, b1, b2, wU]
    simp only [map_mul, map_inv, m_S, m_T]
    decide +kernel
  have e : wA 1 g (wT ^ (-1 : ℤ) * g) * wT⁻¹ = g⁻¹ * (wT * wS⁻¹ * wT * wS) * barW g := by
    unfold wA wCJ; rw [tilW_bar]; simp only [sub_self, neg_zero, zpow_zero, zpow_neg, zpow_one]; group
  have e' : twist (g⁻¹ * (wT⁻¹ * wS)) = g⁻¹ * (wT⁻¹ * wS * wU * (barW (wT⁻¹ * wS))⁻¹) * barW g := by
    unfold twist; rw [map_mul barW g⁻¹, map_inv barW g]; group
  rw [e, e', map_mul, map_mul, key, ← map_mul, ← map_mul]

/-- **Toute** matrice dorée `(a, b; s, a+1)` de déterminant 1 provient du théorème du cœur avec `p = 1` :
il existe un mot `g` tel que `A(g, T⁻¹g) T⁻¹` ait exactement cette matrice, et que `B(g, T⁻¹g)` ait pour
première colonne `(a - 1, s)`. -/
theorem golden_all (a b s : ℤ) (h : a * (a + 1) - b * s = 1) :
    ∃ g : Word, (m (wA 1 g (wT ^ (-1 : ℤ) * g) * wT⁻¹)).1 = !![a, b; s, a + 1] ∧
      (m (wB 1 g (wT ^ (-1 : ℤ) * g))).1 0 0 = a - 1 ∧ (m (wB 1 g (wT ^ (-1 : ℤ) * g))).1 1 0 = s := by
  obtain ⟨x, y, z, t, hd, h1, h2, h3⟩ := golden_is_twisted a b s h
  obtain ⟨k, hk⟩ := exists_word ⟨!![x, y; z, t], by rw [det_fin_two_of]; linarith⟩
  refine ⟨wT⁻¹ * wS * k⁻¹, ?_, ?_⟩
  have e : (wT⁻¹ * wS * k⁻¹)⁻¹ * (wT⁻¹ * wS) = k := by group
  · rw [wA_one, e, m_twist, hk]
    ext i j; fin_cases i <;> fin_cases j <;> simp <;> linarith
  · have eB : m (wB 1 (wT⁻¹ * wS * k⁻¹) (wT ^ (-1 : ℤ) * (wT⁻¹ * wS * k⁻¹))) =
        m k * m (wS⁻¹ * wT * wT * wS⁻¹ * wT * wS) * (m k)⁻¹ := by
      rw [← map_mul, ← map_inv, ← map_mul]; congr 1
      unfold wB
      rw [zpow_add, zpow_neg, zpow_one]; simp only [mul_inv_rev, inv_inv, mul_assoc]; simp
    have eQ : (m (wS⁻¹ * wT * wT * wS⁻¹ * wT * wS)).1 = !![-1, 1; 1, -2] := by
      simp only [map_mul, map_inv, m_S, m_T]; decide +kernel
    rw [eB, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, eQ,
      Matrix.SpecialLinearGroup.coe_inv, hk, adjugate_fin_two_of]
    constructor <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> linarith

end Heart
end Obstruction
#print axioms Obstruction.Heart.wA_one
#print axioms Obstruction.Heart.golden_all
