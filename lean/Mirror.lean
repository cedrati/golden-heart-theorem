/-
Le miroir de la matrice `E = hW`.

Pour un ADN `h`, notons `M(u) = ρ_u(h) K₀(u) − 1`, `v_g(u) = ρ_u(g) e₁` le vecteur quantique de la fraction `g · ∞`,
et `D(u) = det(M v_g, v_{g'})`. Le point `E · c` correspond au mot `h g~ S` (car `g~ = W g W` et `W S · ∞ = ∞`).

`mirror_D` : **`det(M v_{h g~ S}, v_{h g'~ S})(u) = − det(M v_g, v_{g'})(u⁻¹)`**, pour tous les mots `h`, `g`, `g'`
et toute valeur `u` avec `1 + (u − u⁻¹)² ≠ 0`. Remplacer le couple `(c, c')` par `(E · c, E · c')` renverse donc le
polynôme `D` (miroir `u ↔ u⁻¹`), au signe près. En particulier le coefficient `d₂` du zéro double en `u = 1` ne change
qu'au signe près.
-/
import Converse
namespace Obstruction
namespace Mirror
open Matrix Golden F3 Heart Census Germination

section Field
variable {K : Type*} [Field K] (u : Kˣ)

/-- Le déterminant de deux vecteurs du plan. -/
def det2 (x y : Fin 2 → K) : K := x 0 * y 1 - x 1 * y 0

/-- `M = ρ(h) K₀ − 1`, sur un corps. -/
def MF (h : Word) : Matrix (Fin 2) (Fin 2) K := (rep u h).1 * K0 (u : K) - 1

/-- `D = det(M v_g, v_{g'})`. -/
def DF (h g g' : Word) : K :=
  det2 (MF u h *ᵥ ((rep u g).1 *ᵥ ![1, 0])) ((rep u g').1 *ᵥ ![1, 0])

theorem det2_mul (A : Matrix (Fin 2) (Fin 2) K) (x y : Fin 2 → K) :
    det2 (A *ᵥ x) (A *ᵥ y) = A.det * det2 x y := by
  simp [det2, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.det_fin_two]; ring

/-- Le vecteur `w = K₀⁻¹ e₂`. -/
noncomputable def wv : Fin 2 → K :=
  ![(1 + ((u : K) - (u : K)⁻¹) ^ 2)⁻¹, -((u : K) - (u : K)⁻¹) * (1 + ((u : K) - (u : K)⁻¹) ^ 2)⁻¹]

theorem hN2 (hN : 1 + ((u : K) - (u : K)⁻¹) ^ 2 ≠ 0) : (1 : K) - (u : K) ^ 2 + (u : K) ^ 4 ≠ 0 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  intro h0; apply hN
  have : 1 + ((u : K) - (u : K)⁻¹) ^ 2 = ((1 : K) - (u : K) ^ 2 + (u : K) ^ 4) / (u : K) ^ 2 := by
    field_simp; ring
  rw [this, h0, zero_div]

theorem K0_w (hN : 1 + ((u : K) - (u : K)⁻¹) ^ 2 ≠ 0) : K0 (u : K) *ᵥ wv u = ![0, 1] := by
  have h2 := hN2 u hN
  ext i; fin_cases i <;> simp [K0, wv, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> field_simp <;> first | ring1 | linear_combination mul_inv_cancel₀ h2

theorem Fl_w (hN : 1 + ((u : K) - (u : K)⁻¹) ^ 2 ≠ 0) : Fl (u : K) *ᵥ wv u = ![1, 0] := by
  have h2 := hN2 u hN
  ext i; fin_cases i <;> simp [Fl, wv, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> field_simp <;> first | ring1 | linear_combination mul_inv_cancel₀ h2

theorem S_e1 : (rep u wS).1 *ᵥ ![1, 0] = ![0, 1] := by
  rw [rep_S, repS_val]; ext i; fin_cases i <;> simp [rS, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- Le vecteur du point `E · c` : `v_{h g~ S} = ρ(h) K₀ ρ(g) w`. -/
theorem v_E (hN : 1 + ((u : K) - (u : K)⁻¹) ^ 2 ≠ 0) (h g : Word) :
    (rep u (h * tilW g * wS)).1 *ᵥ ![1, 0] = ((rep u h).1 * K0 (u : K)) *ᵥ ((rep u g).1 *ᵥ wv u) := by
  rw [rep_mul, rep_mul, ← Matrix.mulVec_mulVec, S_e1, ← K0_w u hN, Matrix.mulVec_mulVec, Matrix.mul_assoc,
    til_K0]
  simp only [Matrix.mulVec_mulVec, Matrix.mul_assoc]

/-- Le miroir conjugue `M` : `F M(u) = M(u⁻¹) F`. -/
theorem Fl_M (h : Word) : Fl (u : K) * MF u h = MF u⁻¹ h * Fl (u : K) := by
  unfold MF
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, ← Matrix.mul_assoc, ← flip_rep,
    Matrix.mul_assoc, ← flip_K0, Matrix.mul_assoc]

theorem det_K0 : (K0 (u : K)).det = -(1 + ((u : K) - (u : K)⁻¹) ^ 2) := by
  simp [K0, Matrix.det_fin_two]; ring

theorem det_Fl : (Fl (u : K)).det = 1 + ((u : K) - (u : K)⁻¹) ^ 2 := by
  simp [Fl, Matrix.det_fin_two]; ring

/-- **Le miroir de `E`.** -/
theorem mirror_D (hN : 1 + ((u : K) - (u : K)⁻¹) ^ 2 ≠ 0) (h g g' : Word) :
    DF u h (h * tilW g * wS) (h * tilW g' * wS) = -DF u⁻¹ h g g' := by
  set H := (rep u h).1 * K0 (u : K) with hH
  have comm : MF u h * H = H * MF u h := by
    simp only [MF, hH, Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one]
  have detH : H.det = -(1 + ((u : K) - (u : K)⁻¹) ^ 2) := by
    rw [hH, Matrix.det_mul, det_K0, (rep u h).2, one_mul]
  unfold DF
  rw [v_E u hN, v_E u hN, Matrix.mulVec_mulVec, comm, ← Matrix.mulVec_mulVec, det2_mul, detH]
  -- il reste : det2 (M ρ(g) w) (ρ(g') w), à transporter par le miroir
  have key : det2 (MF u h *ᵥ ((rep u g).1 *ᵥ wv u)) ((rep u g').1 *ᵥ wv u) * (1 + ((u : K) - (u : K)⁻¹) ^ 2)
      = det2 (MF u⁻¹ h *ᵥ ((rep u⁻¹ g).1 *ᵥ ![1, 0])) ((rep u⁻¹ g').1 *ᵥ ![1, 0]) := by
    have e1 : Fl (u : K) *ᵥ (MF u h *ᵥ ((rep u g).1 *ᵥ wv u)) = MF u⁻¹ h *ᵥ ((rep u⁻¹ g).1 *ᵥ ![1, 0]) := by
      rw [← Fl_w u hN]; simp only [Matrix.mulVec_mulVec, ← Matrix.mul_assoc, Fl_M]
      simp only [Matrix.mul_assoc, flip_rep]
    have e2 : Fl (u : K) *ᵥ ((rep u g').1 *ᵥ wv u) = (rep u⁻¹ g').1 *ᵥ ![1, 0] := by
      rw [← Fl_w u hN]; simp only [Matrix.mulVec_mulVec, flip_rep]
    rw [← e1, ← e2, det2_mul, det_Fl, mul_comm]
  rw [← key]; ring

end Field
end Mirror
end Obstruction

#print axioms Obstruction.Mirror.mirror_D
