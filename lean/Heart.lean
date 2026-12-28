/-
Note 58 : le théorème du cœur F3 avec flancs compatibles.

Notations : `L = S T⁻¹ S⁻¹` (matrice entière `(1,0;1,1)`), `~` l'automorphisme `T ↦ L`, `S ↦ S⁻¹`
(`g~ = W g W`, `W = (0,1;1,0)`), `K₀ = (δ, 1; 1, -δ)`, `X = uᵖ`,
`τ = ((δ²+1)X - X⁻¹)/δ`, `τ̄ = (X - (δ²+1)X⁻¹)/δ`, et

  `Λ = ( u τ̄ , [p-2] ; 0 , u⁻¹ τ )`.

Pour deux mots `g, g'` on pose
  `A(g,g') = g'⁻¹ S⁻¹ (S T^{-(p-1)} S⁻¹) T g~ S T`      (côté Jones, `ρ(A)` contient `L^{p-1} T`),
  `B(g,g') = g'⁻¹ S⁻¹ T^{p+1} g`                         (côté fraction).

* `core_vec` : si `Λ ρ(g) e₁ = c ρ(g') e₁`, alors `ρ(A) w₋ = (u⁻¹ c) e₁ + u⁻¹ ρ(B) e₁`.
* `Adm` : l'ensemble des paires `(g, g')` engendré par `(1,1)` et `(Lᵖ, T L⁻ᵖ)` par multiplication à gauche
  par `T^{±1}`, par `P^{±1}`/`P'^{±1}` (paraboliques en `1/p` et `(p-1)/p`) et à droite par `Tⁿ`.
* `adm_lam` : toute paire admissible vérifie l'hypothèse, avec `c = u τ̄` ou `c = -τ`.
* `core_laurent` : `J(A) = u⁻¹ Σ(B)` dans `ℤ[u,u⁻¹]`, défaut `τ̄` (type ∞) ou `-u⁻¹ τ` (type 1/p).
-/
import F3
namespace Obstruction
namespace Heart
open Matrix Golden F3

/-- L'automorphisme `~` : `T ↦ S T⁻¹ S⁻¹`, `S ↦ S⁻¹`. -/
def tilW : Word →* Word := FreeGroup.lift (fun b => if b then wS * wT⁻¹ * wS⁻¹ else wS⁻¹)

theorem tilW_S : tilW wS = wS⁻¹ := by simp [tilW, wS]
theorem tilW_T : tilW wT = wS * wT⁻¹ * wS⁻¹ := by simp [tilW, wT]

/-- `Lᵖ`, `L⁻ᵖ`. -/
def wL (p : ℤ) : Word := wS * wT ^ (-p) * wS⁻¹
def wLi (p : ℤ) : Word := wS * wT ^ p * wS⁻¹
/-- Le bloc du cœur côté Jones : `L^{p-1} T`. -/
def wCJ (p : ℤ) : Word := wS * wT ^ (-(p - 1)) * wS⁻¹ * wT
/-- Paraboliques : `P = Lᵖ T L⁻ᵖ` (fixe `1/p`), `P' = (T L⁻ᵖ) T (T L⁻ᵖ)⁻¹` (fixe `(p-1)/p`). -/
def wP (p : ℤ) : Word := wL p * wT * wLi p
def wP' (p : ℤ) : Word := wT * wLi p * wT * wL p * wT ^ (-1 : ℤ)

/-- Les deux mots du théorème. -/
def wA (p : ℤ) (g g' : Word) : Word := g'⁻¹ * wS⁻¹ * wCJ p * tilW g * (wS * wT)
def wB (p : ℤ) (g g' : Word) : Word := g'⁻¹ * wS⁻¹ * wT ^ (p + 1) * g

/-- Paires admissibles (le booléen indique le type : `true` = orbite de `∞`, `false` = orbite de `1/p`). -/
inductive Adm (p : ℤ) : Bool → Word → Word → Prop
  | inf : Adm p true 1 1
  | cusp : Adm p false (wL p) (wT * wLi p)
  | tl {b g g'} : Adm p b g g' → Adm p b (wT * g) (wT * g')
  | tli {b g g'} : Adm p b g g' → Adm p b (wT⁻¹ * g) (wT⁻¹ * g')
  | pl {b g g'} : Adm p b g g' → Adm p b (wP p * g) (wP' p * g')
  | pli {b g g'} : Adm p b g g' → Adm p b ((wP p)⁻¹ * g) ((wP' p)⁻¹ * g')
  | tr {b g g'} (n : ℤ) : Adm p b g g' → Adm p b (g * wT ^ n) (g' * wT ^ n)

section Field
variable {K : Type*} [Field K] (u : Kˣ)

def K0 (v : K) : Matrix (Fin 2) (Fin 2) K := !![v - v⁻¹, 1; 1, -(v - v⁻¹)]

/-- `Λ`, avec `X` à la place de `uᵖ`. -/
noncomputable def Lam (v X : K) : Matrix (Fin 2) (Fin 2) K :=
  !![v * ((X - ((v - v⁻¹) ^ 2 + 1) * X⁻¹) / (v - v⁻¹)), (X * v⁻¹ ^ 2 - (X * v⁻¹ ^ 2)⁻¹) / (v - v⁻¹);
     0, v⁻¹ * ((((v - v⁻¹) ^ 2 + 1) * X - X⁻¹) / (v - v⁻¹))]

/-- La constante de défaut selon le type. -/
noncomputable def cst (v X : K) : Bool → K
  | true => v * ((X - ((v - v⁻¹) ^ 2 + 1) * X⁻¹) / (v - v⁻¹))
  | false => -((((v - v⁻¹) ^ 2 + 1) * X - X⁻¹) / (v - v⁻¹))

theorem rep_SinvK : (rep u wS⁻¹).1 = !![0, 1; -1, 0] := by
  rw [map_inv, rep_S]; exact repSinv_val

theorem rep_mul (w g : Word) : (rep u (w * g)).1 = (rep u w).1 * (rep u g).1 := by rw [map_mul]; rfl

/-- `ρ(g~) K₀ = K₀ ρ(g)` pour tout mot. -/
theorem til_K0 (w : Word) : (rep u (tilW w)).1 * K0 (u : K) = K0 (u : K) * (rep u w).1 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have gen : ∀ b : Bool, (rep u (tilW (FreeGroup.of b))).1 * K0 (u : K) = K0 (u : K) * (rep u (FreeGroup.of b)).1 := by
    intro b; cases b
    · have e : tilW (FreeGroup.of false) = wS⁻¹ := tilW_S
      rw [e, rep_SinvK, rep_of_false, repS_val]
      ext i j; fin_cases i <;> fin_cases j <;> simp [K0, rS, Matrix.mul_apply, Fin.sum_univ_two]
    · have e : tilW (FreeGroup.of true) = wS * wT⁻¹ * wS⁻¹ := tilW_T
      rw [e, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, rep_SinvK,
        map_inv, Matrix.SpecialLinearGroup.coe_inv, rep_S, rep_T, repT_val, repS_val, rep_of_true, repT_val]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [K0, rS, rT, Matrix.mul_apply, Fin.sum_univ_two, adjugate_fin_two] <;> field_simp <;> ring
  induction w using FreeGroup.induction_on with
  | one => simp
  | of b => exact gen b
  | inv_of b _ =>
    have h := gen b
    rw [map_inv, map_inv, map_inv, Matrix.SpecialLinearGroup.coe_inv, Matrix.SpecialLinearGroup.coe_inv]
    set A := (rep u (FreeGroup.of b)).1
    set A' := (rep u (tilW (FreeGroup.of b))).1
    have dA : A.det = 1 := (rep u (FreeGroup.of b)).2
    have dA' : A'.det = 1 := (rep u (tilW (FreeGroup.of b))).2
    have e1 : adjugate A' * A' = 1 := by rw [adjugate_mul, dA', one_smul]
    have e2 : A * adjugate A = 1 := by rw [mul_adjugate, dA, one_smul]
    calc adjugate A' * K0 (u : K) = adjugate A' * K0 (u : K) * (A * adjugate A) := by rw [e2, Matrix.mul_one]
      _ = adjugate A' * (K0 (u : K) * A) * adjugate A := by simp only [Matrix.mul_assoc]
      _ = adjugate A' * (A' * K0 (u : K)) * adjugate A := by rw [h]
      _ = (adjugate A' * A') * K0 (u : K) * adjugate A := by simp only [Matrix.mul_assoc]
      _ = K0 (u : K) * adjugate A := by rw [e1, Matrix.one_mul]
  | mul x y hx hy =>
    rw [map_mul, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
      Matrix.mul_assoc, hy, ← Matrix.mul_assoc, hx, Matrix.mul_assoc]

/-- Lemme d'assemblage (algèbre linéaire pure). -/
theorem assemble (Gi G' Si CJ Gt ST TT G Km L : Matrix (Fin 2) (Fin 2) K) (w e : Fin 2 → K) (c v : K)
    (h1 : Gi * G' = 1) (h2 : ST *ᵥ w = v • (Km *ᵥ e)) (h3 : Gt * Km = Km * G) (h4 : Si * (CJ * Km - TT) = L)
    (h5 : L *ᵥ (G *ᵥ e) = c • (G' *ᵥ e)) :
    (Gi * Si * CJ * Gt * ST) *ᵥ w = (v * c) • e + v • ((Gi * Si * TT * G) *ᵥ e) := by
  have k1 : (Gi * Si * CJ * Gt * ST) *ᵥ w = v • ((Gi * Si * CJ * Km * G) *ᵥ e) := by
    rw [← Matrix.mulVec_mulVec, h2, Matrix.mulVec_smul, Matrix.mulVec_mulVec]
    congr 2; simp only [Matrix.mul_assoc]; rw [h3]
  have k2 : Gi * Si * CJ * Km * G = Gi * (Si * (CJ * Km - TT)) * G + Gi * Si * TT * G := by
    simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc]; abel
  have k3 : (Gi * L * G) *ᵥ e = c • e := by
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, h5, Matrix.mulVec_smul, Matrix.mulVec_mulVec, h1,
      Matrix.one_mulVec]
  rw [k1, k2, h4, Matrix.add_mulVec, k3, smul_add, smul_smul]

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

/-- L'identité matricielle du cœur : `S⁻¹ (ρ(L^{p-1}T) K₀ - ρ(T^{p+1})) = Λ`. -/
theorem core_matrix (p : ℤ) :
    (rep u wS⁻¹).1 * ((rep u (wCJ p)).1 * K0 (u : K) - (rep u (wT ^ (p + 1))).1) = Lam (u : K) ((u : K) ^ p) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [wCJ, map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, rep_Tz u hd, rep_S, rep_T, repT_val,
    repSinv_val, repS_val]
  simp only [zpow_neg, zpow_add₀ hu, zpow_sub₀ hu, zpow_one, inv_inv, neg_sub]
  have hX : (u : K) ^ p ≠ 0 := zpow_ne_zero _ hu
  generalize (u : K) ^ p = X at hX ⊢
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Lam, K0, rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

omit hd in
theorem ST_w : (rep u (wS * wT)).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] = (u : K)⁻¹ • (K0 (u : K) *ᵥ ![1, 0]) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S, rep_T, repT_val, repS_val]
  ext i; fin_cases i <;> simp [K0, rT, rS, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;>
    field_simp <;> ring

/-- **Théorème vectoriel du cœur.** -/
theorem core_vec (p : ℤ) (g g' : Word) (c : K)
    (h : Lam (u : K) ((u : K) ^ p) *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = c • ((rep u g').1 *ᵥ ![1, 0])) :
    (rep u (wA p g g')).1 *ᵥ ![1, -((u : K) - (u : K)⁻¹)] =
      ![(u : K)⁻¹ * c, 0] + (u : K)⁻¹ • ((rep u (wB p g g')).1 *ᵥ ![1, 0]) := by
  have h1 : (rep u g'⁻¹).1 * (rep u g').1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have hA : (rep u (wA p g g')).1 = (rep u g'⁻¹).1 * (rep u wS⁻¹).1 * (rep u (wCJ p)).1 * (rep u (tilW g)).1 *
      (rep u (wS * wT)).1 := by
    simp only [wA, rep_mul]
  have hB : (rep u (wB p g g')).1 = (rep u g'⁻¹).1 * (rep u wS⁻¹).1 * (rep u (wT ^ (p + 1))).1 * (rep u g).1 := by
    simp only [wB, rep_mul]
  rw [hA, hB, assemble _ _ _ _ _ _ _ _ _ _ _ _ c _ h1 (ST_w u) (til_K0 u g) (core_matrix u hd p) h]
  congr 1; ext i; fin_cases i <;> simp

/-- `Λ` commute à `ρ(T)`. -/
theorem Lam_T (X : K) (hX : X ≠ 0) : Lam (u : K) X * rT (u : K) = rT (u : K) * Lam (u : K) X := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Lam, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` entrelace les paraboliques `P` (en `1/p`) et `P'` (en `(p-1)/p`). -/
theorem Lam_P (p : ℤ) :
    Lam (u : K) ((u : K) ^ p) * (rep u (wP p)).1 = (rep u (wP' p)).1 * Lam (u : K) ((u : K) ^ p) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  simp only [wP, wP', wL, wLi, map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, rep_Tz u hd, rep_S, rep_T,
    repT_val, repSinv_val, repS_val]
  simp only [zpow_neg, zpow_one, inv_inv]
  have hX : (u : K) ^ p ≠ 0 := zpow_ne_zero _ hu
  generalize (u : K) ^ p = X at hX ⊢
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Lam, rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

omit hd in
/-- Passage à l'inverse d'un entrelacement. -/
theorem inter_inv (M : Matrix (Fin 2) (Fin 2) K) (w w' : Word)
    (h : M * (rep u w).1 = (rep u w').1 * M) : M * (rep u w⁻¹).1 = (rep u w'⁻¹).1 * M := by
  have e1 : (rep u w'⁻¹).1 * (rep u w').1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have e2 : (rep u w).1 * (rep u w⁻¹).1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]; rfl
  calc M * (rep u w⁻¹).1 = ((rep u w'⁻¹).1 * (rep u w').1) * M * (rep u w⁻¹).1 := by rw [e1, Matrix.one_mul]
    _ = (rep u w'⁻¹).1 * (M * (rep u w).1) * (rep u w⁻¹).1 := by rw [h]; simp only [Matrix.mul_assoc]
    _ = (rep u w'⁻¹).1 * M := by simp only [Matrix.mul_assoc]; rw [e2, Matrix.mul_one]

omit hd in
theorem step0 (M W W' G G' : Matrix (Fin 2) (Fin 2) K) (e : Fin 2 → K) (c : K) (hM : M * W = W' * M)
    (h : M *ᵥ (G *ᵥ e) = c • (G' *ᵥ e)) : M *ᵥ ((W * G) *ᵥ e) = c • ((W' * G') *ᵥ e) :=
  calc M *ᵥ ((W * G) *ᵥ e) = (M * W * G) *ᵥ e := by rw [Matrix.mulVec_mulVec, Matrix.mul_assoc]
    _ = (W' * M * G) *ᵥ e := by rw [hM]
    _ = W' *ᵥ (M *ᵥ (G *ᵥ e)) := by rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, Matrix.mul_assoc]
    _ = c • ((W' * G') *ᵥ e) := by rw [h, Matrix.mulVec_smul, Matrix.mulVec_mulVec]

omit hd in
theorem step (M : Matrix (Fin 2) (Fin 2) K) (w w' g g' : Word) (c : K)
    (hM : M * (rep u w).1 = (rep u w').1 * M)
    (h : M *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = c • ((rep u g').1 *ᵥ ![1, 0])) :
    M *ᵥ ((rep u (w * g)).1 *ᵥ ![1, 0]) = c • ((rep u (w' * g')).1 *ᵥ ![1, 0]) := by
  rw [rep_mul, rep_mul]; exact step0 _ _ _ _ _ _ c hM h

/-- **Toute paire admissible vérifie la condition de flanc**, avec la constante `cst`. -/
theorem adm_lam (p : ℤ) {b : Bool} {g g' : Word} (hA : Adm p b g g') :
    Lam (u : K) ((u : K) ^ p) *ᵥ ((rep u g).1 *ᵥ ![1, 0]) = cst (u : K) ((u : K) ^ p) b • ((rep u g').1 *ᵥ ![1, 0]) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  have hX : (u : K) ^ p ≠ 0 := zpow_ne_zero _ hu
  have hT : Lam (u : K) ((u : K) ^ p) * (rep u wT).1 = (rep u wT).1 * Lam (u : K) ((u : K) ^ p) := by
    rw [rep_T, repT_val]; exact Lam_T u hd _ hX
  induction hA with
  | inf =>
    ext i; fin_cases i <;> simp [Lam, cst, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  | cusp =>
    simp only [wL, wLi, map_mul, map_inv, Matrix.SpecialLinearGroup.coe_mul, rep_Tz u hd, rep_S, rep_T,
      repT_val, repSinv_val, repS_val]
    simp only [zpow_neg, inv_inv]
    generalize (u : K) ^ p = X at hX ⊢
    ext i; fin_cases i <;>
      simp [Lam, cst, rT, rS, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> field_simp <;> ring
  | tl _ ih => exact step u _ wT wT _ _ _ hT ih
  | tli _ ih => exact step u _ _ _ _ _ _ (inter_inv u _ wT wT hT) ih
  | pl _ ih => exact step u _ _ _ _ _ _ (Lam_P u hd p) ih
  | pli _ ih => exact step u _ _ _ _ _ _ (inter_inv u _ _ _ (Lam_P u hd p)) ih
  | tr n _ ih =>
    have eT : (rep u (wT ^ n)).1 *ᵥ ![1, 0] = (u : K) ^ n • ![1, 0] := by
      rw [rep_Tz u hd]; ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    rw [rep_mul, rep_mul, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, eT, Matrix.mulVec_smul, Matrix.mulVec_smul,
      Matrix.mulVec_smul, ih, smul_comm]

end Field

/-! ## Dans `ℤ[u, u⁻¹]` -/

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **Théorème du cœur F3 à flancs compatibles** : pour toute paire admissible `(g, g')`,
`J(A(g,g')) = u⁻¹ Σ(B(g,g'))` exactement, et la ligne du haut a pour défaut `u⁻¹ · cst`
(`τ̄` pour le type ∞, `-u⁻¹ τ` pour le type `1/p` : entrelacs torique `T(2,p)`). -/
theorem core_laurent (p : ℤ) {b : Bool} {g g' : Word} (hA : Adm p b g g') :
    J (wA p g g') = V * Sig (wB p g g') ∧
      algebraMap LP KF ((rep uL (wA p g g')).1 0 0 + (rep uL (wA p g g')).1 0 1 * (V - (uL : LP))
        - V * (rep uL (wB p g g')).1 0 0) = (uK : KF)⁻¹ * cst (uK : KF) ((uK : KF) ^ p) b :=
  JSig_of_vec _ _ _ (core_vec uK dK p g g' _ (adm_lam uK dK p hA))

/-- Toute paire de mots de mêmes matrices entières que `A(g,g')`, `B(g,g')` convient aussi. -/
theorem core_any (p : ℤ) {b : Bool} {g g' : Word} (hA : Adm p b g g') (w w' : Word)
    (hw : m w = m (wA p g g')) (hw' : m w' = m (wB p g g')) : J w = V * Sig w' := by
  rw [J_congr _ _ hw, Sig_congr _ _ hw']; exact (core_laurent p hA).1

end Heart
end Obstruction

#print axioms Obstruction.Heart.til_K0
#print axioms Obstruction.Heart.core_matrix
#print axioms Obstruction.Heart.core_vec
#print axioms Obstruction.Heart.Lam_P
#print axioms Obstruction.Heart.adm_lam
#print axioms Obstruction.Heart.core_laurent
#print axioms Obstruction.Heart.core_any
