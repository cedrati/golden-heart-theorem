/-
Note 58, théorème général des « graines » (note 59) : une graine est un couple de mots (g₁, g₂) et
X = ρ(g₁)K₀ − ρ(g₂). Si X commute à ρ(T), entrelace des couples de générateurs (w, w') et transporte un vecteur
de départ, chaque paire engendrée donne une coïncidence exacte J = u⁻¹Σ.
Instances : le cœur F3 (X = Λ), la graine scalaire m = 2 (X = (u²+u⁻²)·I : toute paire (g, g)),
la graine m = 6 (X = (u²+u⁻²)·Λ₃ : mêmes paires que p = 3).
-/
import HeartExtras
namespace Obstruction
namespace Heart
open Matrix Golden F3

/-- Paires engendrées par une liste de couples de générateurs, à partir de (s₁, s₂). -/
inductive AdmG (gens : List (Word × Word)) (s₁ s₂ : Word) : Word → Word → Prop
  | base : AdmG gens s₁ s₂ s₁ s₂
  | tl {g g'} : AdmG gens s₁ s₂ g g' → AdmG gens s₁ s₂ (wT * g) (wT * g')
  | tli {g g'} : AdmG gens s₁ s₂ g g' → AdmG gens s₁ s₂ (wT⁻¹ * g) (wT⁻¹ * g')
  | gl {g g'} (q : Word × Word) : q ∈ gens → AdmG gens s₁ s₂ g g' → AdmG gens s₁ s₂ (q.1 * g) (q.2 * g')
  | gli {g g'} (q : Word × Word) : q ∈ gens → AdmG gens s₁ s₂ g g' → AdmG gens s₁ s₂ (q.1⁻¹ * g) (q.2⁻¹ * g')
  | tr {g g'} (n : ℤ) : AdmG gens s₁ s₂ g g' → AdmG gens s₁ s₂ (g * wT ^ n) (g' * wT ^ n)

section Field
variable {K : Type*} [Field K] (u : Kˣ)

theorem assemble0 (Gi G' CJ Gt ST TT G Km L : Matrix (Fin 2) (Fin 2) K) (w e : Fin 2 → K) (c v : K)
    (h1 : Gi * G' = 1) (h2 : ST *ᵥ w = v • (Km *ᵥ e)) (h3 : Gt * Km = Km * G) (h4 : CJ * Km - TT = L)
    (h5 : L *ᵥ (G *ᵥ e) = c • (G' *ᵥ e)) :
    (Gi * CJ * Gt * ST) *ᵥ w = (v * c) • e + v • ((Gi * TT * G) *ᵥ e) := by
  have k1 : (Gi * CJ * Gt * ST) *ᵥ w = v • ((Gi * CJ * Km * G) *ᵥ e) := by
    rw [← Matrix.mulVec_mulVec, h2, Matrix.mulVec_smul, Matrix.mulVec_mulVec]
    congr 2; simp only [Matrix.mul_assoc]; rw [h3]
  have k2 : Gi * CJ * Km * G = Gi * (CJ * Km - TT) * G + Gi * TT * G := by
    simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc]; abel
  have k3 : (Gi * L * G) *ᵥ e = c • e := by
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, h5, Matrix.mulVec_smul, Matrix.mulVec_mulVec, h1,
      Matrix.one_mulVec]
  rw [k1, k2, h4, Matrix.add_mulVec, k3, smul_add, smul_smul]

/-- **Théorème de la graine (forme vectorielle).** -/
theorem seed_vec (g₁ g₂ g g' : Word) (X : Matrix (Fin 2) (Fin 2) K) (c : K)
    (hX : (rep u g₁).1 * K0 (u : K) - (rep u g₂).1 = X)
    (h : X *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = c • ((rep u g').1 *ᵥ ![1, 0])) :
    (rep u (g'⁻¹ * g₁ * tilW g * (wS * wT))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * c, 0] + (u : K)⁻¹ • ((rep u (g'⁻¹ * g₂ * g)).1 *ᵥ ![1, 0]) := by
  have h1 : (rep u g'⁻¹).1 * (rep u g').1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have hA : (rep u (g'⁻¹ * g₁ * tilW g * (wS * wT))).1 = (rep u g'⁻¹).1 * (rep u g₁).1 *
      (rep u (tilW g)).1 * (rep u (wS * wT)).1 := by simp only [rep_mul]
  have hB : (rep u (g'⁻¹ * g₂ * g)).1 = (rep u g'⁻¹).1 * (rep u g₂).1 * (rep u g).1 := by simp only [rep_mul]
  rw [hA, hB, assemble0 _ _ _ _ _ _ _ _ _ _ _ c _ h1 (ST_w u) (til_K0 u g) hX h]
  congr 1; ext i; fin_cases i <;> simp

/-- **Propagation** : commutation à ρ(T), entrelacement des générateurs, vecteur de départ ⇒ toute paire engendrée. -/
theorem seed_adm (hd : (u : K) - (u : K)⁻¹ ≠ 0) (X : Matrix (Fin 2) (Fin 2) K) (c : K) (gens : List (Word × Word))
    (s₁ s₂ : Word) (hT : X * rT (u : K) = rT (u : K) * X)
    (hg : ∀ q ∈ gens, X * (rep u q.1).1 = (rep u q.2).1 * X)
    (hs : X *ᵥ ((rep u s₁).1 *ᵥ ![1, 0]) = c • ((rep u s₂).1 *ᵥ ![1, 0])) {g g' : Word}
    (hA : AdmG gens s₁ s₂ g g') : X *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = c • ((rep u g').1 *ᵥ ![1, 0]) := by
  have hT' : X * (rep u wT).1 = (rep u wT).1 * X := by rw [rep_T, repT_val]; exact hT
  induction hA with
  | base => exact hs
  | tl _ ih => exact step u _ wT wT _ _ _ hT' ih
  | tli _ ih => exact step u _ _ _ _ _ _ (inter_inv u _ wT wT hT') ih
  | gl q hq _ ih => exact step u _ _ _ _ _ _ (hg q hq) ih
  | gli q hq _ ih => exact step u _ _ _ _ _ _ (inter_inv u _ _ _ (hg q hq)) ih
  | tr n _ ih =>
    have eT : (rep u (wT ^ n)).1 *ᵥ ![1, 0] = (u : K) ^ n • ![1, 0] := by
      rw [rep_Tz u hd]; ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    rw [rep_mul, rep_mul, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, eT, Matrix.mulVec_smul, Matrix.mulVec_smul,
      Matrix.mulVec_smul, ih, smul_comm]

/-! ### Graines explicites -/

/-- Graine scalaire (m = 2) : g₁ = T S³ T⁻¹ = (−1,2;−1,1), g₂ = S T⁻³ = (0,−1;1,−3). -/
def g1two : Word := wT * wS * wS * wS * wT ^ (-1 : ℤ)
def g2two : Word := wS * wT ^ (-3 : ℤ)
/-- Graine m = 6 : g₁ = (4,7;−3,−5), g₂ = (1,2;−5,−9). -/
def g1six : Word := wT ^ (-2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wS * wS * wT
def g2six : Word := wT ^ (-1 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (-2 : ℤ) *
  wS * wS * wS * wT

omit u in
theorem smulv (a : K) (M : Matrix (Fin 2) (Fin 2) K) (v : Fin 2 → K) : (a • M) *ᵥ v = a • (M *ᵥ v) := by
  ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

theorem seed_two : (rep u g1two).1 * K0 (u : K) - (rep u g2two).1 = ((u : K) ^ 2 + (u : K)⁻¹ ^ 2) • (1 : Matrix (Fin 2) (Fin 2) K) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [g1two, g2two, rep_mul, rep_Tz u hd, rep_S, rep_T, repT_val, repS_val]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [K0, rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem seed_six : (rep u g1six).1 * K0 (u : K) - (rep u g2six).1 =
    ((u : K) ^ 2 + (u : K)⁻¹ ^ 2) • Lam (u : K) ((u : K) ^ (3 : ℤ)) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [g1six, g2six, rep_mul, rep_Tz u hd, rep_S, rep_T, repT_val, repS_val]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [K0, Lam, rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- Graine scalaire : toute paire (g, g). -/
theorem two_vec (g : Word) :
    (rep u (g⁻¹ * g1two * tilW g * (wS * wT))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * ((u : K) ^ 2 + (u : K)⁻¹ ^ 2), 0] + (u : K)⁻¹ • ((rep u (g⁻¹ * g2two * g)).1 *ᵥ ![1, 0]) := by
  apply seed_vec u g1two g2two g g _ _ (seed_two u hd)
  rw [smulv, Matrix.one_mulVec]

/-- Graine m = 6 : les paires admissibles du cœur p = 3. -/
theorem six_vec {b : Bool} {g g' : Word} (hA : Adm 3 b g g') :
    (rep u (g'⁻¹ * g1six * tilW g * (wS * wT))).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * (((u : K) ^ 2 + (u : K)⁻¹ ^ 2) * cst (u : K) ((u : K) ^ (3 : ℤ)) b), 0] +
        (u : K)⁻¹ • ((rep u (g'⁻¹ * g2six * g)).1 *ᵥ ![1, 0]) := by
  apply seed_vec u g1six g2six g g' _ _ (seed_six u hd)
  rw [smulv, adm_lam u hd 3 hA, smul_smul]

end Field

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **Graine générale dans ℤ[u,u⁻¹].** -/
theorem seed_laurent (g₁ g₂ : Word) (X : Matrix (Fin 2) (Fin 2) KF) (c : KF) (gens : List (Word × Word)) (s₁ s₂ : Word)
    (hX : (rep uK g₁).1 * K0 (uK : KF) - (rep uK g₂).1 = X) (hT : X * rT (uK : KF) = rT (uK : KF) * X)
    (hg : ∀ q ∈ gens, X * (rep uK q.1).1 = (rep uK q.2).1 * X)
    (hs : X *ᵥ ((rep uK s₁).1 *ᵥ ![1, 0]) = c • ((rep uK s₂).1 *ᵥ ![1, 0])) {g g' : Word}
    (hA : AdmG gens s₁ s₂ g g') : J (g'⁻¹ * g₁ * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * g₂ * g) :=
  (JSig_of_vec _ _ _ (seed_vec uK g₁ g₂ g g' X c hX (seed_adm uK dK X c gens s₁ s₂ hT hg hs hA))).1

/-- **Graine scalaire m = 2, tout mot g.** -/
theorem two_laurent (g : Word) : J (g⁻¹ * g1two * tilW g * (wS * wT)) = V * Sig (g⁻¹ * g2two * g) :=
  (JSig_of_vec _ _ _ (two_vec uK dK g)).1

/-- **Seconde branche m = 6** (classe (3,3,3)) : pour toute paire admissible du cœur p = 3. -/
theorem six_laurent {b : Bool} {g g' : Word} (hA : Adm 3 b g g') :
    J (g'⁻¹ * g1six * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * g2six * g) :=
  (JSig_of_vec _ _ _ (six_vec uK dK hA)).1

end Heart
end Obstruction

#print axioms Obstruction.Heart.seed_vec
#print axioms Obstruction.Heart.seed_adm
#print axioms Obstruction.Heart.seed_laurent
#print axioms Obstruction.Heart.seed_two
#print axioms Obstruction.Heart.seed_six
#print axioms Obstruction.Heart.two_laurent
#print axioms Obstruction.Heart.six_laurent
