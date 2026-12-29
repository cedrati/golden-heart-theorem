import Mirror
import E2Parity

namespace Obstruction
namespace E2Bridge
open Matrix Golden

/-! ## 1. L'anneau `R₂ = 𝔽₂[x]/x³`, codé par `Fin 8` (bit `i` = coefficient de `xⁱ`) -/

structure R2 where
  v : Fin 8
deriving DecidableEq

def R2.mk' (n : Nat) : R2 := ⟨⟨n % 8, Nat.mod_lt _ (by decide)⟩⟩

instance : Fintype R2 := Fintype.ofEquiv (Fin 8) ⟨R2.mk, R2.v, fun _ => rfl, fun _ => rfl⟩

instance : Zero R2 := ⟨R2.mk' 0⟩
instance : One R2 := ⟨R2.mk' 1⟩
instance : Add R2 := ⟨fun a b => R2.mk' (a.v.val ^^^ b.v.val)⟩
instance : Neg R2 := ⟨fun a => a⟩
instance : Sub R2 := ⟨fun a b => R2.mk' (a.v.val ^^^ b.v.val)⟩
instance : Mul R2 := ⟨fun a b => R2.mk' (E2.rmul a.v.val b.v.val)⟩

theorem r_add_assoc : ∀ a b c : R2, a + b + c = a + (b + c) := by decide
theorem r_zero_add : ∀ a : R2, 0 + a = a := by decide
theorem r_add_zero : ∀ a : R2, a + 0 = a := by decide
theorem r_sub : ∀ a b : R2, a - b = a + -b := by decide
theorem r_neg_add : ∀ a : R2, -a + a = 0 := by decide
theorem r_add_comm : ∀ a b : R2, a + b = b + a := by decide
theorem r_ldist : ∀ a b c : R2, a * (b + c) = a * b + a * c := by decide
theorem r_rdist : ∀ a b c : R2, (a + b) * c = a * c + b * c := by decide
theorem r_zero_mul : ∀ a : R2, 0 * a = 0 := by decide
theorem r_mul_zero : ∀ a : R2, a * 0 = 0 := by decide
theorem r_mul_assoc : ∀ a b c : R2, a * b * c = a * (b * c) := by decide
theorem r_one_mul : ∀ a : R2, 1 * a = a := by decide
theorem r_mul_one : ∀ a : R2, a * 1 = a := by decide
theorem r_mul_comm : ∀ a b : R2, a * b = b * a := by decide

instance : CommRing R2 where
  add_assoc := r_add_assoc
  zero_add := r_zero_add
  add_zero := r_add_zero
  nsmul := nsmulRec
  zsmul := zsmulRec
  sub_eq_add_neg := r_sub
  neg_add_cancel := r_neg_add
  add_comm := r_add_comm
  left_distrib := r_ldist
  right_distrib := r_rdist
  zero_mul := r_zero_mul
  mul_zero := r_mul_zero
  mul_assoc := r_mul_assoc
  one_mul := r_one_mul
  mul_one := r_mul_one
  mul_comm := r_mul_comm

/-- `u = 1 + x`, d'inverse `1 + x + x²`. -/
def uR : R2ˣ := ⟨R2.mk' 3, R2.mk' 7, by decide, by decide⟩

/-- `x²`. -/
def X2 : R2 := R2.mk' 4

/-- Le coefficient constant, morphisme `R₂ → 𝔽₂`. -/
def c0 : R2 →+* ZMod 2 where
  toFun r := ((r.v.val : ℕ) : ZMod 2)
  map_one' := by decide
  map_mul' := by decide
  map_zero' := by decide
  map_add' := by decide


/-! ## 2. Le morphisme `π : ℤ[u^±] → R₂`, `u ↦ 1 + x` -/

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

noncomputable def piR : LP →+* R2 := LaurentPolynomial.eval₂ (Int.castRingHom R2) uR

theorem piR_U : piR U = (uR : R2) := by
  change LaurentPolynomial.eval₂ _ _ (LaurentPolynomial.T 1) = _
  rw [LaurentPolynomial.eval₂_T]; simp

theorem piR_V : piR V = ((uR⁻¹ : R2ˣ) : R2) := by
  have h := congrArg piR (Converse.UV)
  rw [map_mul, map_one, piR_U] at h
  calc piR V = ((uR⁻¹ : R2ˣ) : R2) * ((uR : R2) * piR V) := by rw [← mul_assoc, Units.inv_mul, one_mul]
    _ = _ := by rw [h, mul_one]

/-- Le coefficient constant de `π(p)` est `p(1)` mod 2. -/
theorem c0_piR (p : LP) : c0 (piR p) = ((evL p : ℤ) : ZMod 2) := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq => simp only [map_add, hp, hq, Int.cast_add]
  | C_mul_T n a =>
    have h1 : Units.map (c0 : R2 →* ZMod 2) uR = 1 := Units.ext (by decide)
    have h2 : c0 ((uR ^ n : R2ˣ) : R2) = 1 := by
      change ((Units.map (c0 : R2 →* ZMod 2) (uR ^ n) : (ZMod 2)ˣ) : ZMod 2) = 1
      rw [map_zpow, h1]; simp
    have h3 : evL (LaurentPolynomial.C a * LaurentPolynomial.T n) = a := by
      rw [evL, LaurentPolynomial.eval₂_C_mul_T]; simp
    rw [piR, LaurentPolynomial.eval₂_C_mul_T, map_mul, h2, h3, mul_one]; simp

/-! ## 3. La table `φ : SL₂(ℤ/4) → GL₂(R₂)` (celle de l'agent E2) et `ρ̄ = φ ∘ (mod 4)` -/

def ph (a b c d : ZMod 4) (i : Nat) : R2 := R2.mk' ((E2.phi [a.val, b.val, c.val, d.val]).getD i 0)

def phiM (A : Matrix (Fin 2) (Fin 2) (ZMod 4)) : Matrix (Fin 2) (Fin 2) R2 :=
  !![ph (A 0 0) (A 0 1) (A 1 0) (A 1 1) 0, ph (A 0 0) (A 0 1) (A 1 0) (A 1 1) 1;
     ph (A 0 0) (A 0 1) (A 1 0) (A 1 1) 2, ph (A 0 0) (A 0 1) (A 1 0) (A 1 1) 3]

def U3 : R2 := R2.mk' 3
def U7 : R2 := R2.mk' 7

theorem genS : ∀ a b c d : ZMod 4, a * d - b * c = 1 →
    ph b (-a) d (-c) 0 = ph a b c d 1 ∧ ph b (-a) d (-c) 1 = -ph a b c d 0 ∧
    ph b (-a) d (-c) 2 = ph a b c d 3 ∧ ph b (-a) d (-c) 3 = -ph a b c d 2 := by decide

theorem genSi : ∀ a b c d : ZMod 4, a * d - b * c = 1 →
    ph (-b) a (-d) c 0 = -ph a b c d 1 ∧ ph (-b) a (-d) c 1 = ph a b c d 0 ∧
    ph (-b) a (-d) c 2 = -ph a b c d 3 ∧ ph (-b) a (-d) c 3 = ph a b c d 2 := by decide

theorem genT : ∀ a b c d : ZMod 4, a * d - b * c = 1 →
    ph a (a + b) c (c + d) 0 = ph a b c d 0 * U3 ∧ ph a (a + b) c (c + d) 1 = ph a b c d 0 + ph a b c d 1 * U7 ∧
    ph a (a + b) c (c + d) 2 = ph a b c d 2 * U3 ∧ ph a (a + b) c (c + d) 3 = ph a b c d 2 + ph a b c d 3 * U7 := by
  decide

theorem genTi : ∀ a b c d : ZMod 4, a * d - b * c = 1 →
    ph a (-a + b) c (-c + d) 0 = ph a b c d 0 * U7 ∧ ph a (-a + b) c (-c + d) 1 = -ph a b c d 0 + ph a b c d 1 * U3 ∧
    ph a (-a + b) c (-c + d) 2 = ph a b c d 2 * U7 ∧ ph a (-a + b) c (-c + d) 3 = -ph a b c d 2 + ph a b c d 3 * U3 := by
  decide

theorem ph_one : ph 1 0 0 1 0 = 1 ∧ ph 1 0 0 1 1 = 0 ∧ ph 1 0 0 1 2 = 0 ∧ ph 1 0 0 1 3 = 1 := by decide


local notation "c4" => (Int.castRingHom (ZMod 4))

theorem det4 (X : SLZ) : (X.1.map c4) 0 0 * (X.1.map c4) 1 1 - (X.1.map c4) 0 1 * (X.1.map c4) 1 0 = 1 := by
  have := X.2; rw [Matrix.det_fin_two] at this
  simp only [Matrix.map_apply]
  rw [← map_mul, ← map_mul, ← map_sub, this, map_one]

theorem step (G : SLZ) (Gr : Matrix (Fin 2) (Fin 2) R2)
    (hG : ∀ a b c d : ZMod 4, a * d - b * c = 1 →
      phiM (!![a, b; c, d] * G.1.map c4) = phiM !![a, b; c, d] * Gr) (X : SLZ) :
    phiM ((X * G).1.map c4) = phiM (X.1.map c4) * Gr := by
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.map_mul]
  have e := Matrix.eta_fin_two (X.1.map c4)
  have := hG _ _ _ _ (det4 X)
  rw [← e] at this; exact this

theorem repS_R : (rep uR wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; rfl
theorem repT_R : (rep uR wT).1 = !![U3, 1; 0, U7] := by rw [rep_T]; rfl

theorem stepS (X : SLZ) : phiM ((X * matS).1.map c4) = phiM (X.1.map c4) * !![0, -1; 1, 0] := by
  apply step; intro a b c d hd
  obtain ⟨h1, h2, h3, h4⟩ := genS a b c d hd
  have : matS.1.map c4 = !![0, -1; 1, 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [matS]
  rw [this, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp [phiM, Matrix.mul_apply, Fin.sum_univ_two, h1, h2, h3, h4]

theorem stepT (X : SLZ) : phiM ((X * matT).1.map c4) = phiM (X.1.map c4) * !![U3, 1; 0, U7] := by
  apply step; intro a b c d hd
  obtain ⟨h1, h2, h3, h4⟩ := genT a b c d hd
  have : matT.1.map c4 = !![1, 1; 0, 1] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [matT]
  rw [this, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp [phiM, Matrix.mul_apply, Fin.sum_univ_two, h1, h2, h3, h4]

theorem stepSi (X : SLZ) : phiM ((X * matS⁻¹).1.map c4) = phiM (X.1.map c4) * !![0, 1; -1, 0] := by
  apply step; intro a b c d hd
  obtain ⟨h1, h2, h3, h4⟩ := genSi a b c d hd
  have : (matS⁻¹).1.map c4 = !![0, 1; -1, 0] := by
    rw [Matrix.SpecialLinearGroup.coe_inv]
    ext i j; fin_cases i <;> fin_cases j <;> simp [matS, Matrix.adjugate_fin_two]
  rw [this, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp [phiM, Matrix.mul_apply, Fin.sum_univ_two, h1, h2, h3, h4]

theorem stepTi (X : SLZ) : phiM ((X * matT⁻¹).1.map c4) = phiM (X.1.map c4) * !![U7, -1; 0, U3] := by
  apply step; intro a b c d hd
  obtain ⟨h1, h2, h3, h4⟩ := genTi a b c d hd
  have : (matT⁻¹).1.map c4 = !![1, -1; 0, 1] := by
    rw [Matrix.SpecialLinearGroup.coe_inv]
    ext i j; fin_cases i <;> fin_cases j <;> simp [matT, Matrix.adjugate_fin_two]
  rw [this, Matrix.mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp [phiM, Matrix.mul_apply, Fin.sum_univ_two, h1, h2, h3, h4]

theorem repSi_R : (rep uR wS⁻¹).1 = !![0, 1; -1, 0] := by
  rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repS_R]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two]

theorem repTi_R : (rep uR wT⁻¹).1 = !![U7, -1; 0, U3] := by
  rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repT_R]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two]

theorem rep_phi_aux (w : Word) : ∀ X : SLZ, phiM ((X * m w).1.map c4) = phiM (X.1.map c4) * (rep uR w).1 := by
  induction w using FreeGroup.induction_on with
  | one => intro X; simp
  | of b =>
    intro X; cases b
    · have e1 : m (FreeGroup.of false) = matS := m_S
      have e2 : rep uR (FreeGroup.of false) = rep uR wS := rfl
      rw [e1, e2, repS_R, stepS]
    · have e1 : m (FreeGroup.of true) = matT := m_T
      have e2 : rep uR (FreeGroup.of true) = rep uR wT := rfl
      rw [e1, e2, repT_R, stepT]
  | inv_of b _ =>
    intro X; cases b
    · have e1 : m (FreeGroup.of false)⁻¹ = matS⁻¹ := by rw [map_inv]; exact congrArg _ m_S
      have e2 : rep uR (FreeGroup.of false)⁻¹ = rep uR wS⁻¹ := rfl
      rw [e1, e2, repSi_R, stepSi]
    · have e1 : m (FreeGroup.of true)⁻¹ = matT⁻¹ := by rw [map_inv]; exact congrArg _ m_T
      have e2 : rep uR (FreeGroup.of true)⁻¹ = rep uR wT⁻¹ := rfl
      rw [e1, e2, repTi_R, stepTi]
  | mul x y hx hy =>
    intro X
    rw [map_mul, ← mul_assoc, hy, hx, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.mul_assoc]

theorem phiM_one : phiM ((1 : SLZ).1.map c4) = 1 := by
  obtain ⟨h1, h2, h3, h4⟩ := ph_one
  ext i j; fin_cases i <;> fin_cases j <;> simp [phiM, Matrix.mul_apply, Fin.sum_univ_two, h1, h2, h3, h4]

/-- **`ρ̄ = φ ∘ (mod 4)`** : la réduction de `ρ` modulo `(2, (u − 1)³)` ne dépend que de la matrice entière mod 4. -/
theorem rep_phi (w : Word) : (rep uR w).1 = phiM ((m w).1.map c4) := by
  have := rep_phi_aux w 1
  rw [one_mul, phiM_one, Matrix.one_mul] at this; exact this.symm

/-- Le même énoncé, vu depuis `ℤ[u^±]` : `π(ρ(w)ᵢⱼ) = φ(m(w) mod 4)ᵢⱼ`. -/
theorem piR_rep (w : Word) (i j : Fin 2) : piR ((rep uL w).1 i j) = phiM ((m w).1.map c4) i j := by
  rw [Golden.map_rep uL piR uR piR_U w i j, rep_phi]


/-! ## 4. Le noyau fini, énoncé sur `R₂` et `ℤ/4` -/

def SL4 : List (ZMod 4 × ZMod 4 × ZMod 4 × ZMod 4) := [
  (0, 1, 3, 0), (0, 1, 3, 1), (0, 1, 3, 2), (0, 1, 3, 3), (0, 3, 1, 0), (0, 3, 1, 1),
  (0, 3, 1, 2), (0, 3, 1, 3), (1, 0, 0, 1), (1, 0, 1, 1), (1, 0, 2, 1), (1, 0, 3, 1),
  (1, 1, 0, 1), (1, 1, 1, 2), (1, 1, 2, 3), (1, 1, 3, 0), (1, 2, 0, 1), (1, 2, 1, 3),
  (1, 2, 2, 1), (1, 2, 3, 3), (1, 3, 0, 1), (1, 3, 1, 0), (1, 3, 2, 3), (1, 3, 3, 2),
  (2, 1, 1, 1), (2, 1, 1, 3), (2, 1, 3, 0), (2, 1, 3, 2), (2, 3, 1, 0), (2, 3, 1, 2),
  (2, 3, 3, 1), (2, 3, 3, 3), (3, 0, 0, 3), (3, 0, 1, 3), (3, 0, 2, 3), (3, 0, 3, 3),
  (3, 1, 0, 3), (3, 1, 1, 2), (3, 1, 2, 1), (3, 1, 3, 0), (3, 2, 0, 3), (3, 2, 1, 1),
  (3, 2, 2, 3), (3, 2, 3, 1), (3, 3, 0, 3), (3, 3, 1, 0), (3, 3, 2, 1), (3, 3, 3, 2)]
def pairs4 : List (ZMod 4 × ZMod 4) := [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2), (3, 3)]

/-- Un relevé canonique `(a, b; c, d) ∈ SL₂(ℤ/4)` d'une colonne `(a, c)`. -/
def lift (a c : ZMod 4) : ZMod 4 × ZMod 4 := (pairs4.find? fun p => decide (a * p.2 - p.1 * c = 1)).getD (0, 0)

theorem memSL4 : ∀ a b c d : ZMod 4, a * d - b * c = 1 → (a, b, c, d) ∈ SL4 := by decide

/-- `φ(g) e₁` ne dépend, à une unité `uᵏ` près, que de la colonne `g e₁` mod 4. -/
theorem liftCol : ∀ a b c d : ZMod 4, a * d - b * c = 1 → ∃ k : Fin 4,
    ph a b c d 0 = U3 ^ k.val * ph a (lift a c).1 c (lift a c).2 0 ∧
    ph a b c d 2 = U3 ^ k.val * ph a (lift a c).1 c (lift a c).2 2 := by decide

/-- `det(M v, w)` avec `M = (p, q; r, s) K̄₀ − 1`, `K̄₀ = (u − u⁻¹, 1; 1, −(u − u⁻¹))`. -/
def Fx (p q r s v0 v1 w0 w1 : R2) : R2 :=
  ((p * (U3 - U7) + q - 1) * v0 + (p - q * (U3 - U7)) * v1) * w1
    - ((r * (U3 - U7) + s) * v0 + (r - s * (U3 - U7) - 1) * v1) * w0

local notation "p2" => (ZMod.castHom (show 2 ∣ 4 by norm_num) (ZMod 2))

/-- `E mod 2` est une involution (`E ≠ 1`, `E² = 1`), sur les coefficients. -/
abbrev inv2 (e0 e1 e2 e3 : ZMod 2) : Prop :=
  ¬(e0 = 1 ∧ e1 = 0 ∧ e2 = 0 ∧ e3 = 1) ∧
  (e0 * e0 + e1 * e2 = 1 ∧ e0 * e1 + e1 * e3 = 0 ∧ e2 * e0 + e3 * e2 = 0 ∧ e2 * e1 + e3 * e3 = 1)

/-- Le noyau : `h = (a, b; c, d)`, `E = hW = (b, a; d, c)`. -/
abbrev coreProp (a b c d : ZMod 4) : Prop :=
  inv2 (p2 b) (p2 a) (p2 d) (p2 c) → ∀ μ : ZMod 4, b + c + μ * μ = 0 → ∀ f0 f1 g0 g1 : ZMod 4,
    (b - 1) * f0 + a * f1 = μ * g0 → d * f0 + (c - 1) * f1 = μ * g1 →
    (b - 1) * g0 + a * g1 = -μ * f0 - (μ * μ + 2) * g0 → d * g0 + (c - 1) * g1 = -μ * f1 - (μ * μ + 2) * g1 →
    (p2 f0 ≠ 0 ∨ p2 f1 ≠ 0) → (p2 g0 ≠ 0 ∨ p2 g1 ≠ 0) →
    Fx (ph a b c d 0) (ph a b c d 1) (ph a b c d 2) (ph a b c d 3)
      (ph f0 (lift f0 f1).1 f1 (lift f0 f1).2 0) (ph f0 (lift f0 f1).1 f1 (lift f0 f1).2 2)
      (ph g0 (lift g0 g1).1 g1 (lift g0 g1).2 0) (ph g0 (lift g0 g1).1 g1 (lift g0 g1).2 2) = X2

set_option maxHeartbeats 0 in
theorem core : ∀ t ∈ SL4, coreProp t.1 t.2.1 t.2.2.1 t.2.2.2 := by decide +kernel


/-- Contrôle : le noyau n'est pas vide (il existe des données admissibles de type involution). -/
theorem core_nonvacuous : ∃ t ∈ SL4, inv2 (p2 t.2.1) (p2 t.1) (p2 t.2.2.2) (p2 t.2.2.1) ∧
    ∃ μ f0 f1 g0 g1 : ZMod 4, t.2.1 + t.2.2.1 + μ * μ = 0 ∧
    (t.2.1 - 1) * f0 + t.1 * f1 = μ * g0 ∧ t.2.2.2 * f0 + (t.2.2.1 - 1) * f1 = μ * g1 ∧
    (t.2.1 - 1) * g0 + t.1 * g1 = -μ * f0 - (μ * μ + 2) * g0 ∧
    t.2.2.2 * g0 + (t.2.2.1 - 1) * g1 = -μ * f1 - (μ * μ + 2) * g1 ∧
    (p2 f0 ≠ 0 ∨ p2 f1 ≠ 0) ∧ (p2 g0 ≠ 0 ∨ p2 g1 ≠ 0) := by decide

/-! ## 5. Assemblage -/

theorem Fx_smul (p q r s v0 v1 w0 w1 t t' : R2) :
    Fx p q r s (t * v0) (t * v1) (t' * w0) (t' * w1) = t * t' * Fx p q r s v0 v1 w0 w1 := by
  unfold Fx; ring

theorem unit_X2 : ∀ k j : Fin 4, U3 ^ k.val * U3 ^ j.val * X2 = X2 := by decide

theorem X2_c0 : ∀ r : R2, (U3 - 1) ^ 2 * r = X2 → c0 r = 1 := by decide

theorem uR_val : (uR : R2) = U3 := rfl
theorem uR_inv_val : ((uR⁻¹ : R2ˣ) : R2) = U7 := rfl

/-- `π(D) = det(M̄ v̄_g, v̄_{g'})`, avec les coefficients de `ρ̄`. -/
theorem piR_DL (h g g' : Word) :
    piR (Mirror.DL h g g') = Fx (piR ((rep uL h).1 0 0)) (piR ((rep uL h).1 0 1)) (piR ((rep uL h).1 1 0))
      (piR ((rep uL h).1 1 1)) (piR ((rep uL g).1 0 0)) (piR ((rep uL g).1 1 0))
      (piR ((rep uL g').1 0 0)) (piR ((rep uL g').1 1 0)) := by
  simp only [Mirror.DL, Seeds.ML, Palindrome.K0L, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.sub_apply, Matrix.one_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, if_true, if_false]
  simp only [map_sub, map_mul, map_add, map_one, map_zero, map_neg, piR_U, piR_V, uR_val, uR_inv_val]
  simp
  unfold Fx; ring

theorem prim2 : ∀ a b c d : ZMod 2, a * d - b * c = 1 → a ≠ 0 ∨ c ≠ 0 := by decide

theorem inv2_of (N : Matrix (Fin 2) (Fin 2) (ZMod 2)) (h : N ≠ 1 ∧ N * N = 1) : inv2 (N 0 0) (N 0 1) (N 1 0) (N 1 1) := by
  obtain ⟨h1, h2⟩ := h
  rw [Matrix.eta_fin_two N, Matrix.mul_fin_two, Matrix.one_fin_two] at h2
  rw [Matrix.eta_fin_two N, Matrix.one_fin_two] at h1
  refine ⟨?_, ?_⟩
  · rintro ⟨a, b, c, d⟩; apply h1; rw [a, b, c, d]
  · have := congrFun (congrFun h2 0) 0; have := congrFun (congrFun h2 0) 1
    have := congrFun (congrFun h2 1) 0; have := congrFun (congrFun h2 1) 1
    simp_all


local notation "Wm" => (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)

/-- **Théorème de parité (type involution), de bout en bout.** Soit `h` un ADN et `E = m(h) W` sa matrice entière
(`W = (0, 1; 1, 0)`), avec `tr E = −μ²`, `μ ≠ 0`, et `E mod 2` une involution. Soit `(c, c')` admissible :
`(E − 1) f = μ f'`, où `f = m(g) e₁`, `f' = m(g') e₁`. Si `D_c = DL h g g' = (u − 1)² Q`, alors `d₂ = Q(1)` est impair. -/
theorem d2_odd (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * Wm).trace = -μ ^ 2)
    (hinv : ((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) ≠ 1 ∧
      ((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) * ((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) = 1)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) : Odd (evL Q) := by
  set H := (m h).1 with hH
  set G := (m g).1 with hG
  set G' := (m g').1 with hG'
  have hE : H * Wm = !![H 0 1, H 0 0; H 1 1, H 1 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  -- les relations entières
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
  -- la seconde relation (Cayley–Hamilton), divisée par μ
  have e3 : (H 0 1 - 1) * G' 0 0 + H 0 0 * G' 1 0 = -μ * G 0 0 - (μ * μ + 2) * G' 0 0 := by
    apply mul_left_cancel₀ hμ
    linear_combination (-(H 0 1 + 1 + μ ^ 2)) * e1 + (-H 0 0) * e2
      + (G 0 0 * H 0 1 + G 1 0 * H 0 0) * htr' + G 0 0 * hdet
  have e4 : H 1 1 * G' 0 0 + (H 1 0 - 1) * G' 1 0 = -μ * G 1 0 - (μ * μ + 2) * G' 1 0 := by
    apply mul_left_cancel₀ hμ
    linear_combination (-H 1 1) * e1 + (-(H 1 0 + 1 + μ ^ 2)) * e2
      + (G 0 0 * H 1 1 + G 1 0 * H 1 0) * htr' + G 1 0 * hdet
  -- réduction mod 4
  have c1 := congrArg (Int.cast : ℤ → ZMod 4) e1
  have c2 := congrArg (Int.cast : ℤ → ZMod 4) e2
  have c3 := congrArg (Int.cast : ℤ → ZMod 4) e3
  have c4' := congrArg (Int.cast : ℤ → ZMod 4) e4
  have ctr := congrArg (Int.cast : ℤ → ZMod 4) htr'
  have cdet := congrArg (Int.cast : ℤ → ZMod 4) hdet
  push_cast at c1 c2 c3 c4' ctr cdet
  -- parité des colonnes
  have pg := prim2 _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 2) hdg; push_cast at this; exact this)
  have pg' := prim2 _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 2) hdg'; push_cast at this; exact this)
  -- involution
  have hI := inv2_of _ hinv
  rw [hE] at hI
  simp only [Matrix.map_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, eq_intCast] at hI
  have hp2 : ∀ z : ℤ, p2 ((z : ℤ) : ZMod 4) = ((z : ℤ) : ZMod 2) := fun z => map_intCast _ z
  -- le noyau
  have hmem := memSL4 _ _ _ _ cdet
  have hcore := core _ hmem (by simpa only [hp2] using hI) (μ : ZMod 4) (by linear_combination ctr)
    _ _ _ _ c1 c2 c3 c4' (by simpa only [hp2] using pg) (by simpa only [hp2] using pg')
  -- les relevés
  obtain ⟨k, hk0, hk2⟩ := liftCol _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 4) hdg; push_cast at this; exact this)
  obtain ⟨j, hj0, hj2⟩ := liftCol _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 4) hdg'; push_cast at this; exact this)
  have hD : piR (Mirror.DL h g g') = X2 := by
    rw [piR_DL]
    simp only [piR_rep, phiM, Matrix.map_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, eq_intCast, ← hH, ← hG, ← hG']
    rw [hk0, hk2, hj0, hj2, Fx_smul, hcore, unit_X2]
  rw [hQ, map_mul, map_pow, map_sub, map_one, piR_U, uR_val] at hD
  have := X2_c0 _ hD
  rw [c0_piR] at this
  exact ZMod.intCast_eq_one_iff_odd.mp this


/-- Le noyau, type non involution (`E ≡ 1` ou `E` d'ordre 3 mod 2) : `D̄ = 0`. -/
abbrev coreProp0 (a b c d : ZMod 4) : Prop :=
  ¬ inv2 (p2 b) (p2 a) (p2 d) (p2 c) → ∀ μ : ZMod 4, b + c + μ * μ = 0 → ∀ f0 f1 g0 g1 : ZMod 4,
    (b - 1) * f0 + a * f1 = μ * g0 → d * f0 + (c - 1) * f1 = μ * g1 →
    (b - 1) * g0 + a * g1 = -μ * f0 - (μ * μ + 2) * g0 → d * g0 + (c - 1) * g1 = -μ * f1 - (μ * μ + 2) * g1 →
    (p2 f0 ≠ 0 ∨ p2 f1 ≠ 0) → (p2 g0 ≠ 0 ∨ p2 g1 ≠ 0) →
    Fx (ph a b c d 0) (ph a b c d 1) (ph a b c d 2) (ph a b c d 3)
      (ph f0 (lift f0 f1).1 f1 (lift f0 f1).2 0) (ph f0 (lift f0 f1).1 f1 (lift f0 f1).2 2)
      (ph g0 (lift g0 g1).1 g1 (lift g0 g1).2 0) (ph g0 (lift g0 g1).1 g1 (lift g0 g1).2 2) = 0

set_option maxHeartbeats 0 in
theorem core0 : ∀ t ∈ SL4, coreProp0 t.1 t.2.1 t.2.2.1 t.2.2.2 := by decide +kernel

theorem X2_c0' : ∀ r : R2, (U3 - 1) ^ 2 * r = 0 → c0 r = 0 := by decide

theorem of_inv2 (N : Matrix (Fin 2) (Fin 2) (ZMod 2)) (h : inv2 (N 0 0) (N 0 1) (N 1 0) (N 1 1)) : N ≠ 1 ∧ N * N = 1 := by
  obtain ⟨h1, a, b, c, d⟩ := h
  refine ⟨?_, ?_⟩
  · intro e; apply h1; rw [e]; simp
  · rw [Matrix.eta_fin_two N, Matrix.mul_fin_two, Matrix.one_fin_two, a, b, c, d]

/-- **Compagnon (types neutre et ordre 3)** : si `E mod 2` n'est pas une involution, `d₂ = Q(1)` est pair. -/
theorem d2_even (h g g' : Word) (μ : ℤ) (hμ : μ ≠ 0)
    (htr : ((m h).1 * Wm).trace = -μ ^ 2)
    (hinv : ¬(((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) ≠ 1 ∧
      ((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) * ((m h).1 * Wm).map (Int.castRingHom (ZMod 2)) = 1))
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = μ • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) : Even (evL Q) := by
  set H := (m h).1 with hH
  set G := (m g).1 with hG
  set G' := (m g').1 with hG'
  have hE : H * Wm = !![H 0 1, H 0 0; H 1 1, H 1 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  -- les relations entières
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
  -- la seconde relation (Cayley–Hamilton), divisée par μ
  have e3 : (H 0 1 - 1) * G' 0 0 + H 0 0 * G' 1 0 = -μ * G 0 0 - (μ * μ + 2) * G' 0 0 := by
    apply mul_left_cancel₀ hμ
    linear_combination (-(H 0 1 + 1 + μ ^ 2)) * e1 + (-H 0 0) * e2
      + (G 0 0 * H 0 1 + G 1 0 * H 0 0) * htr' + G 0 0 * hdet
  have e4 : H 1 1 * G' 0 0 + (H 1 0 - 1) * G' 1 0 = -μ * G 1 0 - (μ * μ + 2) * G' 1 0 := by
    apply mul_left_cancel₀ hμ
    linear_combination (-H 1 1) * e1 + (-(H 1 0 + 1 + μ ^ 2)) * e2
      + (G 0 0 * H 1 1 + G 1 0 * H 1 0) * htr' + G 1 0 * hdet
  -- réduction mod 4
  have c1 := congrArg (Int.cast : ℤ → ZMod 4) e1
  have c2 := congrArg (Int.cast : ℤ → ZMod 4) e2
  have c3 := congrArg (Int.cast : ℤ → ZMod 4) e3
  have c4' := congrArg (Int.cast : ℤ → ZMod 4) e4
  have ctr := congrArg (Int.cast : ℤ → ZMod 4) htr'
  have cdet := congrArg (Int.cast : ℤ → ZMod 4) hdet
  push_cast at c1 c2 c3 c4' ctr cdet
  -- parité des colonnes
  have pg := prim2 _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 2) hdg; push_cast at this; exact this)
  have pg' := prim2 _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 2) hdg'; push_cast at this; exact this)
  -- involution
  have hI := fun hh => hinv (of_inv2 _ hh)
  rw [hE] at hI
  simp only [Matrix.map_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, eq_intCast] at hI
  have hp2 : ∀ z : ℤ, p2 ((z : ℤ) : ZMod 4) = ((z : ℤ) : ZMod 2) := fun z => map_intCast _ z
  -- le noyau
  have hmem := memSL4 _ _ _ _ cdet
  have hcore := core0 _ hmem (by intro hh; apply hI; simpa only [hp2] using hh) (μ : ZMod 4) (by linear_combination ctr)
    _ _ _ _ c1 c2 c3 c4' (by simpa only [hp2] using pg) (by simpa only [hp2] using pg')
  -- les relevés
  obtain ⟨k, hk0, hk2⟩ := liftCol _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 4) hdg; push_cast at this; exact this)
  obtain ⟨j, hj0, hj2⟩ := liftCol _ _ _ _ (by have := congrArg (Int.cast : ℤ → ZMod 4) hdg'; push_cast at this; exact this)
  have hD : piR (Mirror.DL h g g') = 0 := by
    rw [piR_DL]
    simp only [piR_rep, phiM, Matrix.map_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, eq_intCast, ← hH, ← hG, ← hG']
    rw [hk0, hk2, hj0, hj2, Fx_smul, hcore, mul_zero]
  rw [hQ, map_mul, map_pow, map_sub, map_one, piR_U, uR_val] at hD
  have := X2_c0' _ hD
  rw [c0_piR] at this
  exact (ZMod.intCast_eq_zero_iff_even).mp this

end E2Bridge
end Obstruction

#print axioms Obstruction.E2Bridge.rep_phi
#print axioms Obstruction.E2Bridge.core
#print axioms Obstruction.E2Bridge.d2_odd
#print axioms Obstruction.E2Bridge.d2_even
