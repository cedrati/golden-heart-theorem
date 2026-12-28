/-
La germination : **toute** coïncidence `J(A) = u⁻¹ Σ(B)` est le début d'une famille infinie, portée par un entrelaceur
qui agit comme une translation rationnelle.

Notations : `g₁ = A (ST)⁻¹`, `g₂ = B`, `K₀ = (δ, 1; 1, −δ)`, `X = ρ(g₁)K₀ − ρ(g₂)`, `h = g₂⁻¹ g₁`, `~` le jumelage (`g~ = W g W`).

1. `J(A) = u⁻¹Σ(B)` dit exactement que le coin inférieur gauche de `X` est nul (`X_corner`).
2. La symétrie `u ↔ u⁻¹` (`flip_rep`, `flip_K0`) donne alors `X ρ(T) = ρ(T) X` (`X_comm`).
3. Le point de germination : `P = h T~ h⁻¹`, `Q = g₁ (g₂⁻¹ T g₂)~ g₁⁻¹`. On a `X ρ(P) = ρ(Q) X` (`germ`).
4. Les dénominateurs de la famille `(Pⁿ, Qⁿ)` valent `s + nα − n² m² s³`, avec `m = a − b` (`den_formula`).
-/
import Census
namespace Obstruction
namespace Germination
open Matrix Golden F3 Heart Census

section Field
variable {K : Type*} [Field K] (u : Kˣ)

/-- La matrice qui échange `u` et `u⁻¹`. -/
def Fl (v : K) : Matrix (Fin 2) (Fin 2) K := !![1, -(v - v⁻¹); v - v⁻¹, 1]

theorem flip_rep (w : Word) : (rep u⁻¹ w).1 * Fl (u : K) = Fl (u : K) * (rep u w).1 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have key : ∀ x : Word, (rep u⁻¹ x).1 * Fl (u : K) = Fl (u : K) * (rep u x).1 →
      (rep u⁻¹ x⁻¹).1 * Fl (u : K) = Fl (u : K) * (rep u x⁻¹).1 := by
    intro x hx
    have i1 : (rep u⁻¹ x⁻¹).1 * (rep u⁻¹ x).1 = 1 := by
      rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
    have i2 : (rep u x).1 * (rep u x⁻¹).1 = 1 := by
      rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]; rfl
    calc _ = (rep u⁻¹ x⁻¹).1 * (Fl (u : K) * (rep u x).1) * (rep u x⁻¹).1 := by
          rw [Matrix.mul_assoc, Matrix.mul_assoc, i2, Matrix.mul_one]
      _ = _ := by rw [← hx, ← Matrix.mul_assoc, i1, Matrix.one_mul]
  induction w using FreeGroup.induction_on with
  | one => simp
  | of b =>
    cases b
    · rw [rep_of_false, rep_of_false]
      ext i j; fin_cases i <;> fin_cases j <;> simp [repS, Fl, Matrix.mul_apply, Fin.sum_univ_two]
    · rw [rep_of_true, rep_of_true, repT_inv_val, repT_val]
      ext i j; fin_cases i <;> fin_cases j <;> simp [rT, Fl, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring
  | inv_of b ih => exact key _ ih
  | mul x y hx hy =>
    rw [rep_mul, rep_mul, Matrix.mul_assoc, hy, ← Matrix.mul_assoc, hx, Matrix.mul_assoc]

theorem flip_K0 : K0 ((u⁻¹ : Kˣ) : K) * Fl (u : K) = Fl (u : K) * K0 (u : K) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [K0, Fl, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- `X = ρ(g₁)K₀ − ρ(g₂)`. -/
def XX (g₁ g₂ : Word) : Matrix (Fin 2) (Fin 2) K := (rep u g₁).1 * K0 (u : K) - (rep u g₂).1

theorem flip_X (g₁ g₂ : Word) : XX u⁻¹ g₁ g₂ * Fl (u : K) = Fl (u : K) * XX u g₁ g₂ := by
  unfold XX
  rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_assoc, flip_K0, ← Matrix.mul_assoc, flip_rep, flip_rep, Matrix.mul_assoc]

/-- Si le coin de `X` est nul en `u` et en `u⁻¹`, alors `X₀₀ − X₁₁ = δ X₀₁`. -/
theorem X_diag (hd : (u : K) - (u : K)⁻¹ ≠ 0) (g₁ g₂ : Word) (h0 : XX u g₁ g₂ 1 0 = 0) (h1 : XX u⁻¹ g₁ g₂ 1 0 = 0) :
    XX u g₁ g₂ 0 0 - XX u g₁ g₂ 1 1 = ((u : K) - (u : K)⁻¹) * XX u g₁ g₂ 0 1 := by
  have f := flip_X u g₁ g₂
  generalize XX u⁻¹ g₁ g₂ = Y at f h1
  generalize XX u g₁ g₂ = Z at f h0 ⊢
  have f0 := congrFun (congrFun f 1) 0
  have f1 := congrFun (congrFun f 1) 1
  simp only [Fl, Matrix.mul_apply, Fin.sum_univ_two, h0, h1] at f0 f1
  simp at f0 f1
  apply mul_left_cancel₀ hd
  linear_combination ((u : K) - (u : K)⁻¹) * f1 - f0

theorem X_comm (Z : Matrix (Fin 2) (Fin 2) K) (h0 : Z 1 0 = 0) (h : Z 0 0 - Z 1 1 = ((u : K) - (u : K)⁻¹) * Z 0 1) :
    Z * rT (u : K) = rT (u : K) * Z := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [rT, Matrix.mul_apply, Fin.sum_univ_two, h0]
  · ring
  · linear_combination h
  · ring

/-- Le point de germination. -/
def gP (g₁ g₂ : Word) : Word := g₂⁻¹ * g₁ * tilW wT * (g₂⁻¹ * g₁)⁻¹
def gQ (g₁ g₂ : Word) : Word := g₁ * tilW (g₂⁻¹ * wT * g₂) * g₁⁻¹

theorem K0_sq : K0 (u : K) * K0 (u : K) = (((u : K) - (u : K)⁻¹) ^ 2 + 1) • (1 : Matrix (Fin 2) (Fin 2) K) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [K0, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem rinv (w : Word) : (rep u w⁻¹).1 * (rep u w).1 = 1 := by
  rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
theorem rinv' (w : Word) : (rep u w).1 * (rep u w⁻¹).1 = 1 := by
  rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]; rfl

/-- **L'entrelacement au point de germination.** Seule hypothèse sur `X` : il commute à `ρ(T)`. -/
theorem germ (hN : ((u : K) - (u : K)⁻¹) ^ 2 + 1 ≠ 0) (g₁ g₂ : Word)
    (hT : XX u g₁ g₂ * (rep u wT).1 = (rep u wT).1 * XX u g₁ g₂) :
    XX u g₁ g₂ * (rep u (gP g₁ g₂)).1 = (rep u (gQ g₁ g₂)).1 * XX u g₁ g₂ := by
  set k := K0 (u : K) with hk
  set X := XX u g₁ g₂ with hX
  set H := (rep u (g₂⁻¹ * g₁)).1 with hH
  set G := (rep u g₂).1 with hG
  set Gi := (rep u g₂⁻¹).1 with hGi
  set T := (rep u wT).1 with hTT
  set Y := (rep u g₁).1 * k with hY
  have eX : X = Y - G := rfl
  have eH : H = Gi * (rep u g₁).1 := rep_mul u _ _
  have g1 : Gi * G = 1 := rinv u g₂
  have g2 : G * Gi = 1 := rinv' u g₂
  have eHk : H * k = Gi * Y := by rw [eH, hY, Matrix.mul_assoc]
  -- les deux membres, multipliés à droite par `H k`
  have L : X * (rep u (gP g₁ g₂)).1 * (H * k) = X * (Gi * Y) * T := by
    have e : (rep u (gP g₁ g₂)).1 * H = H * (rep u (tilW wT)).1 := by
      rw [gP, rep_mul, rep_mul, ← hH, Matrix.mul_assoc, rinv, Matrix.mul_one]
    calc _ = X * ((rep u (gP g₁ g₂)).1 * H) * k := by simp only [Matrix.mul_assoc]
      _ = X * H * ((rep u (tilW wT)).1 * k) := by rw [e]; simp only [Matrix.mul_assoc]
      _ = _ := by rw [til_K0, ← eHk]; simp only [Matrix.mul_assoc]; rfl
  have R : (rep u (gQ g₁ g₂)).1 * X * (H * k) = Y * Gi * X * T := by
    have e : X * (Gi * Y) = Y * Gi * X := by
      rw [eX, Matrix.sub_mul, Matrix.mul_sub, ← Matrix.mul_assoc G, g2, Matrix.one_mul, Matrix.mul_assoc Y Gi G, g1, Matrix.mul_one,
        Matrix.mul_assoc Y Gi Y]
    have e1 : (rep u g₁⁻¹).1 * Y = k := by rw [hY, ← Matrix.mul_assoc, rinv, Matrix.one_mul]
    have e2 : (rep u (gQ g₁ g₂)).1 * Y = Y * (Gi * T * G) := by
      rw [gQ, rep_mul, rep_mul, Matrix.mul_assoc _ _ Y, e1, Matrix.mul_assoc, til_K0, rep_mul, rep_mul, ← Matrix.mul_assoc]
    calc _ = (rep u (gQ g₁ g₂)).1 * (X * (Gi * Y)) := by rw [eHk, Matrix.mul_assoc]
      _ = ((rep u (gQ g₁ g₂)).1 * Y) * (Gi * X) := by rw [e]; simp only [Matrix.mul_assoc]
      _ = Y * Gi * T * (G * Gi) * X := by rw [e2]; simp only [Matrix.mul_assoc]
      _ = _ := by rw [g2, Matrix.mul_one, Matrix.mul_assoc _ T X, ← hT]; simp only [Matrix.mul_assoc]
  have LR : X * (Gi * Y) = Y * Gi * X := by
    rw [eX, Matrix.sub_mul, Matrix.mul_sub, ← Matrix.mul_assoc G, g2, Matrix.one_mul, Matrix.mul_assoc Y Gi G, g1, Matrix.mul_one,
      Matrix.mul_assoc Y Gi Y]
  have E : X * (rep u (gP g₁ g₂)).1 * (H * k) = (rep u (gQ g₁ g₂)).1 * X * (H * k) := by rw [L, R, LR]
  have E2 : X * (rep u (gP g₁ g₂)).1 * (H * k) * (k * (rep u (g₂⁻¹ * g₁)⁻¹).1) =
      (rep u (gQ g₁ g₂)).1 * X * (H * k) * (k * (rep u (g₂⁻¹ * g₁)⁻¹).1) := by rw [E]
  have c : H * k * (k * (rep u (g₂⁻¹ * g₁)⁻¹).1) = (((u : K) - (u : K)⁻¹) ^ 2 + 1) • 1 := by
    rw [Matrix.mul_assoc, ← Matrix.mul_assoc k k, hk, K0_sq, Matrix.smul_mul, Matrix.one_mul, Matrix.mul_smul, hH, rinv']
  rw [Matrix.mul_assoc _ (H * k), Matrix.mul_assoc _ (H * k), c, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Matrix.mul_one] at E2
  exact smul_right_injective _ hN E2

theorem germ_pow (g₁ g₂ P Q : Word) (h : XX u g₁ g₂ * (rep u P).1 = (rep u Q).1 * XX u g₁ g₂) : ∀ n : ℕ,
    XX u g₁ g₂ * (rep u (P ^ n)).1 = (rep u (Q ^ n)).1 * XX u g₁ g₂
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ, pow_succ, rep_mul, rep_mul, ← Matrix.mul_assoc, germ_pow g₁ g₂ P Q h n, Matrix.mul_assoc, h, Matrix.mul_assoc]
end Field

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **Une coïncidence, c'est un coin nul**, en `u` comme en `u⁻¹`. -/
theorem X_corner (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) (v : KFˣ) (f : LP →+* KF) (hf : f U = v) :
    XX v g₁ g₂ 1 0 = 0 := by
  have hv : (v : KF) ≠ 0 := v.ne_zero
  have hV : f V = (v : KF)⁻¹ := by
    have : f V * f U = 1 := by rw [← map_mul, Units.inv_mul, map_one]
    rw [hf] at this; exact eq_inv_of_mul_eq_one_left this
  have h1 := congrArg f h
  rw [J_eq, map_add f, map_mul f, map_mul f, map_sub f, hV, hf, map_rep uL f v hf, map_rep uL f v hf, Sig, map_rep uL f v hf] at h1
  have h2 := congrFun (ST_w v) 0
  have h3 := congrFun (ST_w v) 1
  rw [rep_mul] at h1
  simp only [XX]
  generalize (rep v (wS * wT)).1 = R at h1 h2 h3
  simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.smul_apply, Pi.smul_apply, smul_eq_mul, K0] at h2 h3
  simp at h2 h3
  simp only [Matrix.mul_apply, Fin.sum_univ_two] at h1
  have h4 : (v : KF)⁻¹ * ((rep v g₁).1 * K0 (v : KF) - (rep v g₂).1) 1 0 = 0 := by
    simp only [Matrix.sub_apply, Matrix.mul_apply, Fin.sum_univ_two, K0, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_fin_one]
    linear_combination h1 - (rep v g₁).1 1 0 * h2 - (rep v g₁).1 1 1 * h3
  exact (mul_eq_zero.mp h4).resolve_left (inv_ne_zero hv)

theorem hN6 : ((uK : KF) - (uK : KF)⁻¹) ^ 2 + 1 ≠ 0 := by
  intro h
  have h1 : (U - V) ^ 2 + 1 = 0 := by
    apply alg_inj
    rw [map_add, map_pow, map_sub, map_one, map_zero, ← uK_val, ← uK_inv_val, Units.val_inv_eq_inv_val]; exact h
  have := congrArg evL h1
  rw [map_add, map_pow, map_sub, evL_u, NoteA.evL_V, map_one, map_zero] at this
  norm_num at this

/-- **`X` commute à `ρ(T)` pour toute coïncidence.** -/
theorem coincidence_comm (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) :
    XX uK g₁ g₂ 1 0 = 0 ∧ XX uK g₁ g₂ 0 0 - XX uK g₁ g₂ 1 1 = ((uK : KF) - (uK : KF)⁻¹) * XX uK g₁ g₂ 0 1 := by
  have a := X_corner g₁ g₂ h uK (algebraMap LP KF) rfl
  have b := X_corner g₁ g₂ h uK⁻¹ ((algebraMap LP KF).comp NoteA.bar) (by
    rw [RingHom.comp_apply, NoteA.bar_U, ← uK_inv_val])
  exact ⟨a, X_diag uK dK g₁ g₂ a b⟩

/-- **L'entrelaceur de la conjecture** : pour toute coïncidence, `X` commute à `ρ(T)` et entrelace `ρ(P)` et `ρ(Q)`. -/
theorem intertwiner (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) :
    XX uK g₁ g₂ * (rep uK wT).1 = (rep uK wT).1 * XX uK g₁ g₂ ∧
    XX uK g₁ g₂ * (rep uK (gP g₁ g₂)).1 = (rep uK (gQ g₁ g₂)).1 * XX uK g₁ g₂ := by
  obtain ⟨a, b⟩ := coincidence_comm g₁ g₂ h
  have c := X_comm uK _ a b
  rw [← repT_val, ← rep_T] at c
  exact ⟨c, germ uK hN6 g₁ g₂ c⟩

/-- **Toutes les paires engendrées par `(T, T)` et `(P, Q)` à partir d'une coïncidence sont des coïncidences.** -/
theorem all_pairs (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) {g g' : Word}
    (hA : AdmG [(gP g₁ g₂, gQ g₁ g₂)] 1 1 g g') : J (g'⁻¹ * g₁ * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * g₂ * g) := by
  obtain ⟨a, b⟩ := coincidence_comm g₁ g₂ h
  refine seed_laurent g₁ g₂ (XX uK g₁ g₂) (XX uK g₁ g₂ 0 0) _ 1 1 rfl (X_comm uK _ a b) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact (intertwiner g₁ g₂ h).2
  · ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two, a]

theorem adm_pow (g₁ g₂ : Word) : ∀ n : ℕ, AdmG [(gP g₁ g₂, gQ g₁ g₂)] 1 1 (gP g₁ g₂ ^ n) (gQ g₁ g₂ ^ n)
  | 0 => by simpa using AdmG.base
  | n + 1 => by
    rw [pow_succ', pow_succ']
    exact AdmG.gl (gP g₁ g₂, gQ g₁ g₂) (by simp) (adm_pow g₁ g₂ n)

/-! ### Les entiers -/

/-- En `u = 1`, `X` est `(m, t; 0, m)` : une translation de `t/m`. -/
theorem X_one (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) :
    (m g₁).1 1 1 = (m g₂).1 1 0 ∧ (m g₁).1 0 1 - (m g₂).1 0 0 = (m g₁).1 1 0 - (m g₂).1 1 1 := by
  obtain ⟨a, b⟩ := coincidence_comm g₁ g₂ h
  have e : (uK : KF)⁻¹ = algebraMap LP KF V := by rw [← uK_inv_val, Units.val_inv_eq_inv_val]
  simp only [XX, Matrix.sub_apply, Matrix.mul_apply, Fin.sum_univ_two, K0] at a b
  simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one] at a b
  rw [e, uK_val, ← rep_K, ← rep_K, ← rep_K] at a
  rw [e, uK_val, ← rep_K, ← rep_K, ← rep_K, ← rep_K, ← rep_K, ← rep_K, ← rep_K] at b
  simp only [← map_mul, ← map_sub, ← map_add, ← map_neg, ← map_one (algebraMap LP KF)] at a b
  rw [← map_zero (algebraMap LP KF)] at a
  have a' := congrArg evL (alg_inj a)
  have b' := congrArg evL (alg_inj b)
  simp only [map_mul, map_sub, map_add, map_neg, map_one, map_zero, evL_u, NoteA.evL_V, ev_rep uL evL evL_u] at a' b'
  constructor <;> linarith

/-- La parabolique `E T E⁻¹`, avec `E` de première colonne `(e, f)`. -/
def par (e f : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![1 + e * f, -(e * e); f * f, 1 - e * f]
theorem par_sq (e f : ℤ) : (par e f - 1) * (par e f - 1) = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [par, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem m_tilT (g : Word) : (m (g * tilW wT * g⁻¹)).1 = par ((m g).1 0 1) ((m g).1 1 1) := by
  have hd := Matrix.det_fin_two (m g).1
  rw [(m g).2] at hd
  rw [map_mul, map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_inv, tilW_T, map_mul, map_mul, map_inv, map_inv, m_S, m_T, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_inv, Matrix.SpecialLinearGroup.coe_inv]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [par, matS, matT, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]
  · linear_combination -hd
  · ring
  · ring
  · linear_combination -hd

/-- **La formule des dénominateurs** : `s + nα − n² m² s³`, avec `m = a − b`. -/
theorem den_formula (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) : ∃ α : ℤ, ∀ n : ℕ,
    (m ((gQ g₁ g₂ ^ n)⁻¹ * g₂ * gP g₁ g₂ ^ n)).1 1 0 =
      (m g₂).1 1 0 + n * α - n ^ 2 * ((m g₁).1 0 1 - (m g₂).1 0 0) ^ 2 * (m g₂).1 1 0 ^ 3 := by
  obtain ⟨x1, x2⟩ := X_one g₁ g₂ h
  have d1 := Matrix.det_fin_two (m g₁).1
  have d2 := Matrix.det_fin_two (m g₂).1
  rw [(m g₁).2] at d1; rw [(m g₂).2] at d2
  have eP : (m (gP g₁ g₂)).1 = par ((m (g₂⁻¹ * g₁)).1 0 1) ((m (g₂⁻¹ * g₁)).1 1 1) := m_tilT _
  have eQ : (m (gQ g₁ g₂)).1 = par ((m (g₁ * tilW g₂⁻¹)).1 0 1) ((m (g₁ * tilW g₂⁻¹)).1 1 1) := by
    rw [← m_tilT]; congr 2; simp only [gQ, map_mul, map_inv, mul_inv_rev, inv_inv, mul_assoc]
  have t0 := m_til g₂⁻¹
  have eh : (m (g₂⁻¹ * g₁)).1 = (m g₂).1.adjugate * (m g₁).1 := by
    rw [map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_inv]
  have ek : (m (g₁ * tilW g₂⁻¹)).1 = (m g₁).1 * (m (tilW g₂⁻¹)).1 := by rw [map_mul, Matrix.SpecialLinearGroup.coe_mul]
  rw [map_inv m g₂, Matrix.SpecialLinearGroup.coe_inv] at t0
  generalize (m (tilW g₂⁻¹)).1 = M at t0 ek
  have t01 := congrFun (congrFun t0 0) 0
  have t11 := congrFun (congrFun t0 1) 0
  simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two] at t01 t11
  have zP : ((m (gP g₁ g₂)).1 - 1) * ((m (gP g₁ g₂)).1 - 1) = 0 := by rw [eP]; exact par_sq _ _
  have zQ : ((m (gQ g₁ g₂)).1 - 1) * ((m (gQ g₁ g₂)).1 - 1) = 0 := by rw [eQ]; exact par_sq _ _
  refine ⟨((m g₂).1 * ((m (gP g₁ g₂)).1 - 1) - ((m (gQ g₁ g₂)).1 - 1) * (m g₂).1) 1 0, fun n => ?_⟩
  have e : (m ((gQ g₁ g₂ ^ n)⁻¹ * g₂ * gP g₁ g₂ ^ n)).1 =
      (1 - (n : ℤ) • ((m (gQ g₁ g₂)).1 - 1)) * (m g₂).1 * (1 + (n : ℤ) • ((m (gP g₁ g₂)).1 - 1)) := by
    rw [map_mul, map_mul, map_inv, map_pow, map_pow, Matrix.SpecialLinearGroup.coe_mul,
      Matrix.SpecialLinearGroup.coe_mul, par_inv _ zQ, Matrix.SpecialLinearGroup.coe_pow, par_pow _ zP]
  have e1 : (m (g₂⁻¹ * g₁)).1 0 1 = (m g₂).1 1 1 * (m g₁).1 0 1 - (m g₂).1 0 1 * (m g₁).1 1 1 := by
    rw [eh]; simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]; ring
  have e2 : (m (g₂⁻¹ * g₁)).1 1 1 = -(m g₂).1 1 0 * (m g₁).1 0 1 + (m g₂).1 0 0 * (m g₁).1 1 1 := by
    rw [eh]; simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]
  have e3 : (m (g₁ * tilW g₂⁻¹)).1 0 1 = -(m g₁).1 0 0 * (m g₂).1 1 0 + (m g₁).1 0 1 * (m g₂).1 1 1 := by
    rw [ek]; simp [Matrix.mul_apply, Fin.sum_univ_two, t01, t11]
  have e4 : (m (g₁ * tilW g₂⁻¹)).1 1 1 = -(m g₁).1 1 0 * (m g₂).1 1 0 + (m g₁).1 1 1 * (m g₂).1 1 1 := by
    rw [ek]; simp [Matrix.mul_apply, Fin.sum_univ_two, t01, t11]
  rw [e, eP, eQ, e1, e2, e3, e4]
  generalize (n : ℤ) = N
  generalize (m g₁).1 0 0 = q at *
  generalize (m g₁).1 0 1 = p at *
  generalize (m g₁).1 1 0 = r at *
  generalize (m g₁).1 1 1 = s' at *
  have hs : s' = (m g₂).1 1 0 := x1
  have hr : r = p - (m g₂).1 0 0 + (m g₂).1 1 1 := by linarith
  subst hr; subst hs
  simp [-zsmul_eq_mul, par, Matrix.mul_apply, Fin.sum_univ_two]
  generalize (m g₂).1 0 0 = b at *
  generalize (m g₂).1 0 1 = x at *
  generalize (m g₂).1 1 0 = s at *
  generalize (m g₂).1 1 1 = y at *
  linear_combination N ^ 2 * (p - b) ^ 2 * s ^ 3 * ((b * y - x * s) * d1 + d2)

/-- Les deux premières colonnes ne peuvent pas être égales, sauf si `s` divise 2. -/
theorem ne_of_two_lt (g₁ g₂ : Word) (h : J (g₁ * (wS * wT)) = V * Sig g₂) (hs : 2 < |(m g₂).1 1 0|) :
    (m g₁).1 0 1 - (m g₂).1 0 0 ≠ 0 := by
  intro h0
  obtain ⟨x1, x2⟩ := X_one g₁ g₂ h
  have d1 := Matrix.det_fin_two (m g₁).1
  have d2 := Matrix.det_fin_two (m g₂).1
  rw [(m g₁).2] at d1; rw [(m g₂).2] at d2
  have h1 : (m g₁).1 0 1 = (m g₂).1 0 0 := by linarith
  have h2 : (m g₁).1 1 0 = (m g₂).1 1 1 := by linarith
  rw [x1, h1, h2] at d1
  have dv : (m g₂).1 1 0 ∣ 2 := ⟨(m g₁).1 0 0 - (m g₂).1 0 1, by linear_combination d1 + d2⟩
  have := Int.le_of_dvd (by norm_num) ((abs_dvd _ _).mpr dv)
  omega

theorem infinite_of_quadratic (f : ℕ → ℤ) (s α c : ℤ) (hc : c ≠ 0) (hf : ∀ n : ℕ, f n = s + n * α - n ^ 2 * c) :
    (Set.range fun n => (f n).natAbs).Infinite := by
  intro hfin
  obtain ⟨M, hM⟩ := hfin.bddAbove
  have b : ∀ n : ℕ, |f n| ≤ M := fun n => by
    have := hM ⟨n, rfl⟩
    rw [Int.abs_eq_natAbs]; exact_mod_cast this
  set n : ℕ := 4 * M + 1 with hn
  have e : 2 * (n : ℤ) ^ 2 * c = 2 * f n - f (2 * n) - f 0 := by
    rw [hf n, hf (2 * n), hf 0]; push_cast; ring
  have b1 := abs_le.mp (b n)
  have b2 := abs_le.mp (b (2 * n))
  have b3 := abs_le.mp (b 0)
  have hn' : (n : ℤ) = 4 * M + 1 := by rw [hn]; push_cast; ring
  have hM0 : (0 : ℤ) ≤ M := Int.natCast_nonneg M
  have h1 : (n : ℤ) ≤ (n : ℤ) ^ 2 := by nlinarith
  rcases lt_or_gt_of_ne hc with h | h
  · have : (n : ℤ) ^ 2 * c ≤ -(n : ℤ) ^ 2 := by nlinarith [sq_nonneg (n : ℤ)]
    linarith [b1.1, b1.2, b2.1, b2.2, b3.1, b3.2]
  · have : (n : ℤ) ^ 2 ≤ (n : ℤ) ^ 2 * c := by nlinarith [sq_nonneg (n : ℤ)]
    linarith [b1.1, b1.2, b2.1, b2.2, b3.1, b3.2]

/-- `(A, B)` est le début d'une famille infinie : des coïncidences exactes, le nœud et la fraction ayant le même dénominateur à
chaque rang, et une infinité de dénominateurs différents. -/
def Family (A B : Word) : Prop := ∃ A' B' : ℕ → Word, A' 0 = A ∧ B' 0 = B ∧
  (∀ n, J (A' n) = V * Sig (B' n)) ∧ (∀ n, (m (A' n)).1 1 0 = (m (B' n)).1 1 0) ∧
  (Set.range fun n => ((m (B' n)).1 1 0).natAbs).Infinite

/-- **Théorème (germination).** Toute coïncidence `J(A) = u⁻¹ Σ(B)`, de dénominateur `|s| > 2`, est le début d'une famille infinie. -/
theorem every_coincidence (A B : Word) (h : J A = V * Sig B) (hs : 2 < |(m B).1 1 0|) : Family A B := by
  obtain ⟨g₁, rfl⟩ : ∃ g₁, A = g₁ * (wS * wT) := ⟨A * (wS * wT)⁻¹, by group⟩
  have hc : ∀ n : ℕ, J ((gQ g₁ B ^ n)⁻¹ * g₁ * tilW (gP g₁ B ^ n) * (wS * wT)) = V * Sig ((gQ g₁ B ^ n)⁻¹ * B * gP g₁ B ^ n) :=
    fun n => all_pairs g₁ B h (adm_pow g₁ B n)
  refine ⟨_, _, ?_, ?_, hc, fun n => ?_, ?_⟩
  · simp
  · simp
  · have e := congrArg evL (hc n)
    rwa [NoteA.evL_J, map_mul evL, NoteA.evL_V, one_mul, Sig, ev_rep uL evL evL_u] at e
  · obtain ⟨α, hα⟩ := den_formula g₁ B h
    have hs0 : (m B).1 1 0 ≠ 0 := by intro h0; rw [h0] at hs; norm_num at hs
    exact infinite_of_quadratic _ _ α (((m g₁).1 0 1 - (m B).1 0 0) ^ 2 * (m B).1 1 0 ^ 3)
      (mul_ne_zero (pow_ne_zero _ (ne_of_two_lt g₁ B h hs)) (pow_ne_zero _ hs0)) (fun n => by rw [hα n]; ring)

/-- `Σ(T^j w) = u^(−j) Σ(w)`. -/
theorem Sig_T (j : ℤ) (w : Word) : Sig (wT ^ j * w) = ((uL ^ (-j) : LPˣ) : LP) * Sig w := by
  apply alg_inj
  rw [map_mul, Sig, Sig, rep_K, rep_K, rep_mul, rep_Tz uK dK]
  have : algebraMap LP KF ((uL ^ (-j) : LPˣ) : LP) = (uK : KF) ^ (-j) := by
    rw [← Units.val_zpow_eq_zpow_val, uK, ← map_zpow]; rfl
  rw [this]; simp [Matrix.mul_apply, Fin.sum_univ_two]
theorem Sig_SS (w : Word) : Sig (wS * wS * w) = -Sig w := by
  rw [Sig, Sig, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S]
  simp [repS, Matrix.mul_apply, Fin.sum_univ_two]

/-- **À une unité près.** Si `J(A) = ± u^k Σ(B)`, on remplace `B` par `± T^j B` (la même fraction, à un entier près). -/
theorem every_coincidence_unit (A B : Word) (k : ℤ) (hs : 2 < |(m B).1 1 0|)
    (h : J A = ((uL ^ k : LPˣ) : LP) * Sig B ∨ J A = -(((uL ^ k : LPˣ) : LP) * Sig B)) :
    Family A (wT ^ (-1 - k) * B) ∨ Family A (wS * wS * (wT ^ (-1 - k) * B)) := by
  have e : V * Sig (wT ^ (-1 - k) * B) = ((uL ^ k : LPˣ) : LP) * Sig B := by
    rw [Sig_T, ← mul_assoc, ← Units.val_mul]; congr 2
    rw [← zpow_neg_one, ← zpow_add]; congr 1; ring
  have d : (m (wT ^ (-1 - k) * B)).1 1 0 = (m B).1 1 0 := by
    rw [map_mul, map_zpow, m_T, Matrix.SpecialLinearGroup.coe_mul, matT_z]; simp [Matrix.mul_apply, Fin.sum_univ_two]
  have d' : (m (wS * wS * (wT ^ (-1 - k) * B))).1 1 0 = -(m B).1 1 0 := by
    rw [← d, map_mul, map_mul, m_S, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul]
    simp [matS, Matrix.mul_apply, Fin.sum_univ_two]
  rcases h with h | h
  · exact Or.inl (every_coincidence _ _ (by rw [h, e]) (by rwa [d]))
  · exact Or.inr (every_coincidence _ _ (by rw [h, Sig_SS, mul_neg, e]) (by rwa [d', abs_neg]))

end Germination
end Obstruction

#print axioms Obstruction.Germination.flip_rep
#print axioms Obstruction.Germination.intertwiner
#print axioms Obstruction.Germination.germ
#print axioms Obstruction.Germination.all_pairs
#print axioms Obstruction.Germination.X_one
#print axioms Obstruction.Germination.den_formula
#print axioms Obstruction.Germination.every_coincidence
#print axioms Obstruction.Germination.every_coincidence_unit
