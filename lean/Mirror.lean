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

/-! ## Le miroir dans `ℤ[u, 1/u]` et le coefficient `d₂` -/

section Laurent
open NoteA LaurentPolynomial Seeds Palindrome Converse

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- `D(u) = det(M v_g, v_{g'})`, comme polynôme de Laurent à coefficients entiers. -/
noncomputable def DL (h g g' : Word) : LP :=
  (ML h *ᵥ ((rep uL g).1 *ᵥ ![1, 0])) 0 * ((rep uL g').1 *ᵥ ![1, 0]) 1
  - (ML h *ᵥ ((rep uL g).1 *ᵥ ![1, 0])) 1 * ((rep uL g').1 *ᵥ ![1, 0]) 0

theorem DL_map {K : Type*} [Field K] (f : LP →+* K) (v : Kˣ) (hf : f U = v) (h g g' : Word) :
    f (DL h g g') = DF v h g g' := by
  have hf' : f V = (v : K)⁻¹ := by
    have := congrArg f UV
    rw [map_mul, map_one, hf] at this; exact eq_inv_of_mul_eq_one_right this
  simp only [DL, DF, det2, MF, ML, K0L, K0, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.sub_apply, Matrix.one_apply, map_sub, map_mul, map_add, map_one, map_zero, Golden.map_rep uL f v hf, hf, hf',
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, map_neg, if_true, if_false]
  simp

theorem evL_bar (p : LP) : evL (bar p) = evL p := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq => simp only [map_add, hp, hq]
  | C_mul_T n a =>
    have h1 : Units.map (evL : LP →* ℤ) uL = 1 := Units.ext evL_u
    have h2 : evL ((uL⁻¹ ^ n : LPˣ) : LP) = 1 := by
      change ((Units.map (evL : LP →* ℤ) (uL⁻¹ ^ n) : ℤˣ) : ℤ) = 1
      rw [map_zpow, map_inv, h1]; simp
    have h3 : evL (C a * T n) = a := by rw [evL, eval₂_C_mul_T]; simp
    rw [bar, eval₂_C_mul_T, map_mul, h2, h3, eq_intCast, map_intCast, mul_one, Int.cast_id]

/-- **Le miroir de `E`, dans `ℤ[u, 1/u]`** : `D_{E·c}(u) = −D_c(u⁻¹)`. -/
theorem mirror_DL (h g g' : Word) : DL h (h * tilW g * wS) (h * tilW g' * wS) = -bar (DL h g g') := by
  apply alg_inj
  have hN : 1 + ((uK : KF) - (uK : KF)⁻¹) ^ 2 ≠ 0 := by rw [add_comm]; exact hN6
  have hb : ((algebraMap LP KF).comp bar) U = ((uK⁻¹ : KFˣ) : KF) := by
    rw [RingHom.comp_apply, bar_U, uK_inv_val]
  rw [DL_map (algebraMap LP KF) uK rfl, mirror_D uK hN, map_neg, ← RingHom.comp_apply,
    DL_map ((algebraMap LP KF).comp bar) uK⁻¹ hb]

/-- `D` s'écrit au plus d'une façon `(u − 1)² Q` : `ℤ[u, 1/u]` est intègre et `u − 1 ≠ 0`. -/
theorem factor_unique (P Q₁ Q₂ : LP) (h₁ : P = (U - 1) ^ 2 * Q₁) (h₂ : P = (U - 1) ^ 2 * Q₂) : Q₁ = Q₂ := by
  have hne : (U - 1) ^ 2 ≠ 0 := by
    apply pow_ne_zero
    intro h0
    have := congrArg (LaurentPolynomial.eval₂ (Int.castRingHom ℚ) (Units.mk0 (2 : ℚ) two_ne_zero)) h0
    rw [map_sub, map_one, map_zero] at this
    have e : LaurentPolynomial.eval₂ (Int.castRingHom ℚ) (Units.mk0 (2 : ℚ) two_ne_zero) U = 2 := by
      change LaurentPolynomial.eval₂ _ _ (T 1) = _; rw [eval₂_T]; simp
    rw [e] at this; norm_num at this
  exact mul_left_cancel₀ hne (h₁.symm.trans h₂)

/-- **Le coefficient `d₂` change seulement de signe.** Si `D_c = (u − 1)² Q`, avec `d₂ = Q(1)`, alors
`D_{E·c} = (u − 1)² Q'` avec `Q'(1) = −Q(1)`. Donc `|d₂(E·c)| = |d₂(c)|`. -/
theorem mirror_d2 (h g g' : Word) (Q : LP) (hQ : DL h g g' = (U - 1) ^ 2 * Q) :
    ∃ Q' : LP, DL h (h * tilW g * wS) (h * tilW g' * wS) = (U - 1) ^ 2 * Q' ∧ evL Q' = -evL Q := by
  refine ⟨-(V ^ 2 * bar Q), ?_, ?_⟩
  · rw [mirror_DL, hQ, map_mul, map_pow, map_sub, map_one, bar_U]
    linear_combination (bar Q * (1 + U * V - 2 * V)) * UV
  · rw [map_neg, map_mul, map_pow, evL_V, evL_bar]; ring

end Laurent

/-! ## La loi parabolique, au niveau des polynômes -/

section Parabolic
variable {K : Type*} [Field K]

/-- Une conjuguée de matrice triangulaire : `G T G⁻¹ v = r v + ((p − r) x₁ + q x₂) G e₁`, avec `(x₁, x₂) = G⁻¹ v`,
`x₁ = det(v, G e₂)`, `x₂ = det(G e₁, v)`. -/
theorem conj_tri (G : Matrix (Fin 2) (Fin 2) K) (hG : G.det = 1) (p q r : K) (v : Fin 2 → K) :
    (G * !![p, q; 0, r] * G.adjugate) *ᵥ v
      = r • v + ((p - r) * det2 v (G *ᵥ ![0, 1]) + q * det2 (G *ᵥ ![1, 0]) v) • (G *ᵥ ![1, 0]) := by
  rw [Matrix.det_fin_two] at hG
  ext i; fin_cases i
  · simp [det2, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply, Matrix.adjugate_fin_two]
    linear_combination (r * v 0) * hG
  · simp [det2, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply, Matrix.adjugate_fin_two]
    linear_combination (r * v 1) * hG

theorem det2_add_smul (x y a b : Fin 2 → K) (r s α β : K) :
    det2 (r • x + α • a) (s • y + β • b) = r * s * det2 x y + r * β * det2 x b + α * s * det2 a y + α * β * det2 a b := by
  simp [det2]; ring

theorem det2_mulVec_add (X : Matrix (Fin 2) (Fin 2) K) (r α : K) (x a : Fin 2 → K) :
    X *ᵥ (r • x + α • a) = r • (X *ᵥ x) + α • (X *ᵥ a) := by
  rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul]

variable (u : Kˣ)

/-- `α_k(v) = (uᵏ − u⁻ᵏ) det(v, w₀) + [k] det(v₀, v)`, avec `v₀ = ρ(g₀) e₁`, `w₀ = ρ(g₀) e₂`. -/
noncomputable def alph (k : ℤ) (g₀ : Word) (v : Fin 2 → K) : K :=
  ((u : K) ^ k - (u : K) ^ (-k)) * det2 v ((rep u g₀).1 *ᵥ ![0, 1])
    + ((u : K) ^ k - (u : K) ^ (-k)) / ((u : K) - (u : K)⁻¹) * det2 ((rep u g₀).1 *ᵥ ![1, 0]) v

/-- `ρ(g₀ Tᵏ g₀⁻¹) v = u⁻ᵏ v + α_k(v) v₀`. -/
theorem rep_par (hd : (u : K) - (u : K)⁻¹ ≠ 0) (k : ℤ) (g₀ : Word) (v : Fin 2 → K) :
    (rep u (g₀ * wT ^ k * g₀⁻¹)).1 *ᵥ v = (u : K) ^ (-k) • v + alph u k g₀ v • ((rep u g₀).1 *ᵥ ![1, 0]) := by
  have hinv : (rep u g₀⁻¹).1 = ((rep u g₀).1).adjugate := by
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv]
  rw [rep_mul, rep_mul, rep_Tz u hd, hinv, conj_tri _ (rep u g₀).2]
  simp only [alph]

/-- **La loi parabolique, au niveau des polynômes.** Pour `P = g₀ Tᵏ g₀⁻¹` (qui fixe `c₀ = g₀ · ∞`) et
`P' = g₀' Tᵏ g₀'⁻¹` (qui fixe le partenaire `c₀'`) :
`D(P c, P' c') = u⁻²ᵏ D(c, c') + u⁻ᵏ (α' det(M v_c, v₀') + α det(M v₀, v_c')) + α α' D(c₀, c₀')`. -/
theorem parabolic_D (hd : (u : K) - (u : K)⁻¹ ≠ 0) (k : ℤ) (h g g' g₀ g₀' : Word) :
    DF u h (g₀ * wT ^ k * g₀⁻¹ * g) (g₀' * wT ^ k * g₀'⁻¹ * g')
      = (u : K) ^ (-k) * (u : K) ^ (-k) * DF u h g g'
        + (u : K) ^ (-k) * alph u k g₀' ((rep u g').1 *ᵥ ![1, 0])
            * det2 (MF u h *ᵥ ((rep u g).1 *ᵥ ![1, 0])) ((rep u g₀').1 *ᵥ ![1, 0])
        + alph u k g₀ ((rep u g).1 *ᵥ ![1, 0]) * (u : K) ^ (-k)
            * det2 (MF u h *ᵥ ((rep u g₀).1 *ᵥ ![1, 0])) ((rep u g').1 *ᵥ ![1, 0])
        + alph u k g₀ ((rep u g).1 *ᵥ ![1, 0]) * alph u k g₀' ((rep u g').1 *ᵥ ![1, 0]) * DF u h g₀ g₀' := by
  unfold DF
  rw [rep_mul u _ g, rep_mul u _ g', ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, rep_par u hd, rep_par u hd,
    det2_mulVec_add, det2_add_smul]

end Parabolic

end Mirror
end Obstruction

#print axioms Obstruction.Mirror.mirror_D
#print axioms Obstruction.Mirror.mirror_DL
#print axioms Obstruction.Mirror.factor_unique
#print axioms Obstruction.Mirror.mirror_d2
#print axioms Obstruction.Mirror.parabolic_D
