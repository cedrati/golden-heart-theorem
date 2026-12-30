import Mirror

/-!
# Loi mod 7 pour les jumelles (agent L7)

Réduction de `ρ` modulo `(7, (u − 1)³)` : anneau `R₇ = 𝔽₇[x]/x³`, `u ↦ 1 + x`.
* `first_order` : `ρ̄(w) P ≡ P · (m w mod 7)  (mod x²)` avec `P = 1 + xJ`, `J = (0, 1; −1, 0)`
  (le premier ordre de `ρ` est un cobord : aucune table n'est nécessaire) ;
* `core7` : noyau fini (1 764 cas) pour la matrice `E` des jumelles ;
* `d2_mod7` : `d₂ · n ≡ 2 − 4 n²  (mod 7)`, `n = det(f′, f)` ;
* `d2_ne_zero_of_mod7` : si `n ≢ ±2 (mod 7)`, alors `d₂ ≠ 0`.
-/

namespace Obstruction
namespace L7
open Matrix Golden

/-! ## 1. L'anneau `R₇ = 𝔽₇[x]/x³` -/

@[ext] structure R7 where
  a : ZMod 7
  b : ZMod 7
  c : ZMod 7
deriving DecidableEq

instance : Zero R7 := ⟨⟨0, 0, 0⟩⟩
instance : One R7 := ⟨⟨1, 0, 0⟩⟩
instance : Add R7 := ⟨fun p q => ⟨p.a + q.a, p.b + q.b, p.c + q.c⟩⟩
instance : Neg R7 := ⟨fun p => ⟨-p.a, -p.b, -p.c⟩⟩
instance : Sub R7 := ⟨fun p q => ⟨p.a - q.a, p.b - q.b, p.c - q.c⟩⟩
instance : Mul R7 := ⟨fun p q => ⟨p.a * q.a, p.a * q.b + p.b * q.a, p.a * q.c + p.b * q.b + p.c * q.a⟩⟩
instance : NatCast R7 := ⟨fun n => ⟨n, 0, 0⟩⟩
instance : IntCast R7 := ⟨fun n => ⟨n, 0, 0⟩⟩

@[simp] theorem zero_a : (0 : R7).a = 0 := rfl
@[simp] theorem zero_b : (0 : R7).b = 0 := rfl
@[simp] theorem zero_c : (0 : R7).c = 0 := rfl
@[simp] theorem one_a : (1 : R7).a = 1 := rfl
@[simp] theorem one_b : (1 : R7).b = 0 := rfl
@[simp] theorem one_c : (1 : R7).c = 0 := rfl
@[simp] theorem add_a (p q : R7) : (p + q).a = p.a + q.a := rfl
@[simp] theorem add_b (p q : R7) : (p + q).b = p.b + q.b := rfl
@[simp] theorem add_c (p q : R7) : (p + q).c = p.c + q.c := rfl
@[simp] theorem neg_a (p : R7) : (-p).a = -p.a := rfl
@[simp] theorem neg_b (p : R7) : (-p).b = -p.b := rfl
@[simp] theorem neg_c (p : R7) : (-p).c = -p.c := rfl
@[simp] theorem sub_a (p q : R7) : (p - q).a = p.a - q.a := rfl
@[simp] theorem sub_b (p q : R7) : (p - q).b = p.b - q.b := rfl
@[simp] theorem sub_c (p q : R7) : (p - q).c = p.c - q.c := rfl
@[simp] theorem mul_a (p q : R7) : (p * q).a = p.a * q.a := rfl
@[simp] theorem mul_b (p q : R7) : (p * q).b = p.a * q.b + p.b * q.a := rfl
@[simp] theorem mul_c (p q : R7) : (p * q).c = p.a * q.c + p.b * q.b + p.c * q.a := rfl
@[simp] theorem nat_a (n : ℕ) : (n : R7).a = n := rfl
@[simp] theorem nat_b (n : ℕ) : (n : R7).b = 0 := rfl
@[simp] theorem nat_c (n : ℕ) : (n : R7).c = 0 := rfl
@[simp] theorem int_a (n : ℤ) : (n : R7).a = n := rfl
@[simp] theorem int_b (n : ℤ) : (n : R7).b = 0 := rfl
@[simp] theorem int_c (n : ℤ) : (n : R7).c = 0 := rfl

instance : CommRing R7 where
  add_assoc _ _ _ := by ext <;> simp <;> ring
  zero_add _ := by ext <;> simp
  add_zero _ := by ext <;> simp
  nsmul := nsmulRec
  zsmul := zsmulRec
  sub_eq_add_neg _ _ := by ext <;> simp <;> ring
  neg_add_cancel _ := by ext <;> simp
  add_comm _ _ := by ext <;> simp <;> ring
  left_distrib _ _ _ := by ext <;> simp <;> ring
  right_distrib _ _ _ := by ext <;> simp <;> ring
  zero_mul _ := by ext <;> simp
  mul_zero _ := by ext <;> simp
  mul_assoc _ _ _ := by ext <;> simp <;> ring
  one_mul _ := by ext <;> simp
  mul_one _ := by ext <;> simp
  mul_comm _ _ := by ext <;> simp <;> ring
  natCast_zero := by ext <;> simp
  natCast_succ _ := by ext <;> simp
  intCast_ofNat _ := by ext <;> simp
  intCast_negSucc _ := by ext <;> simp [Int.negSucc_eq]

def X : R7 := ⟨0, 1, 0⟩
def U3 : R7 := ⟨1, 1, 0⟩
def U7 : R7 := ⟨1, 6, 1⟩
def u7 : R7ˣ := ⟨U3, U7, by decide, by decide⟩
theorem u7_val : (u7 : R7) = U3 := rfl
theorem u7_inv_val : ((u7⁻¹ : R7ˣ) : R7) = U7 := rfl

/-- Le coefficient constant. -/
def c0 : R7 →+* ZMod 7 where
  toFun r := r.a
  map_one' := rfl
  map_mul' _ _ := rfl
  map_zero' := rfl
  map_add' _ _ := rfl

/-! ## 2. Le morphisme `π₇ : ℤ[u^±] → R₇` -/

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

noncomputable def pi7 : LP →+* R7 := LaurentPolynomial.eval₂ (Int.castRingHom R7) u7

theorem pi7_U : pi7 U = (u7 : R7) := by
  change LaurentPolynomial.eval₂ _ _ (LaurentPolynomial.T 1) = _
  rw [LaurentPolynomial.eval₂_T]; simp

theorem pi7_V : pi7 V = ((u7⁻¹ : R7ˣ) : R7) := by
  have h := congrArg pi7 (Converse.UV)
  rw [map_mul, map_one, pi7_U] at h
  calc pi7 V = ((u7⁻¹ : R7ˣ) : R7) * ((u7 : R7) * pi7 V) := by rw [← mul_assoc, Units.inv_mul, one_mul]
    _ = _ := by rw [h, mul_one]

theorem c0_pi7 (p : LP) : c0 (pi7 p) = ((evL p : ℤ) : ZMod 7) := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq => simp only [map_add, hp, hq, Int.cast_add]
  | C_mul_T n a =>
    have h1 : Units.map (c0 : R7 →* ZMod 7) u7 = 1 := Units.ext (by decide)
    have h2 : c0 ((u7 ^ n : R7ˣ) : R7) = 1 := by
      change ((Units.map (c0 : R7 →* ZMod 7) (u7 ^ n) : (ZMod 7)ˣ) : ZMod 7) = 1
      rw [map_zpow, h1]; simp
    have h3 : evL (LaurentPolynomial.C a * LaurentPolynomial.T n) = a := by
      rw [evL, LaurentPolynomial.eval₂_C_mul_T]; simp
    rw [pi7, LaurentPolynomial.eval₂_C_mul_T, map_mul, h2, h3, mul_one]; simp

/-- Le coefficient de `x²` de `π₇((u − 1)² Q)` est `Q(1)` mod 7. -/
theorem pi7_sq (Q : LP) : (pi7 ((U - 1) ^ 2 * Q)).c = ((evL Q : ℤ) : ZMod 7) := by
  rw [← c0_pi7, map_mul, map_pow, map_sub, map_one, pi7_U, u7_val]
  change _ = (pi7 Q).a
  simp [pow_two, U3]

/-! ## 3. Le premier ordre : `ρ̄(w) P ≡ P m̄(w)  (mod x²)` -/

/-- Une matrice est nulle modulo `x²`. -/
def Q2 (A : Matrix (Fin 2) (Fin 2) R7) : Prop := ∀ i j, (A i j).a = 0 ∧ (A i j).b = 0

theorem q2_add {A B : Matrix (Fin 2) (Fin 2) R7} (hA : Q2 A) (hB : Q2 B) : Q2 (A + B) := by
  intro i j; obtain ⟨a1, a2⟩ := hA i j; obtain ⟨b1, b2⟩ := hB i j
  simp [a1, a2, b1, b2]

theorem q2_mul_left (A : Matrix (Fin 2) (Fin 2) R7) {B : Matrix (Fin 2) (Fin 2) R7} (hB : Q2 B) : Q2 (A * B) := by
  intro i j
  obtain ⟨b1, b2⟩ := hB 0 j; obtain ⟨c1, c2⟩ := hB 1 j
  simp [Matrix.mul_apply, Fin.sum_univ_two, b1, b2, c1, c2]

theorem q2_mul_right {A : Matrix (Fin 2) (Fin 2) R7} (hA : Q2 A) (B : Matrix (Fin 2) (Fin 2) R7) : Q2 (A * B) := by
  intro i j
  obtain ⟨b1, b2⟩ := hA i 0; obtain ⟨c1, c2⟩ := hA i 1
  simp [Matrix.mul_apply, Fin.sum_univ_two, b1, b2, c1, c2]

def P7 : Matrix (Fin 2) (Fin 2) R7 := !![1, X; -X, 1]
def P7' : Matrix (Fin 2) (Fin 2) R7 := !![1 - X * X, -X; X, 1 - X * X]

theorem P7_inv : P7 * P7' = 1 := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> decide

local notation "c7" => (Int.castRingHom R7)

noncomputable abbrev Gb (w : Word) : Matrix (Fin 2) (Fin 2) R7 := (m w).1.map c7

theorem repS7 : (rep u7 wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; rfl
theorem repT7 : (rep u7 wT).1 = !![U3, 1; 0, U7] := by rw [rep_T]; rfl

theorem mapS : (matS.1.map c7) = !![0, -1; 1, 0] := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [matS]
theorem mapT : (matT.1.map c7) = !![1, 1; 0, 1] := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [matT]

theorem fo_S : Q2 ((rep u7 (FreeGroup.of false)).1 * P7 - P7 * Gb (FreeGroup.of false)) := by
  have e1 : m (FreeGroup.of false) = matS := m_S
  rw [Gb, e1, mapS, show FreeGroup.of false = wS from rfl, repS7]
  intro i j; fin_cases i <;> fin_cases j <;> decide

theorem fo_T : Q2 ((rep u7 (FreeGroup.of true)).1 * P7 - P7 * Gb (FreeGroup.of true)) := by
  have e1 : m (FreeGroup.of true) = matT := m_T
  rw [Gb, e1, mapT, show FreeGroup.of true = wT from rfl, repT7]
  intro i j; fin_cases i <;> fin_cases j <;> decide

theorem q2_neg {A : Matrix (Fin 2) (Fin 2) R7} (hA : Q2 A) : Q2 (-A) := by
  intro i j; obtain ⟨a1, a2⟩ := hA i j
  simp only [Matrix.neg_apply, neg_a, neg_b, a1, a2, neg_zero, and_self]

theorem alg (A B P G G' : Matrix (Fin 2) (Fin 2) R7) (r1 : A * B = 1) (g1 : G * G' = 1) :
    A * P - P * G' = -(A * (B * P - P * G) * G') := by
  rw [Matrix.mul_sub, Matrix.sub_mul, ← Matrix.mul_assoc A B P, r1, Matrix.one_mul, ← Matrix.mul_assoc A P G,
    Matrix.mul_assoc (A * P) G G', g1, Matrix.mul_one]
  abel

theorem fo_inv (w : Word) (h : Q2 ((rep u7 w).1 * P7 - P7 * Gb w)) :
    Q2 ((rep u7 w⁻¹).1 * P7 - P7 * Gb w⁻¹) := by
  have r1 : (rep u7 w⁻¹).1 * (rep u7 w).1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have g1 : Gb w * Gb w⁻¹ = 1 := by
    rw [Gb, Gb, ← Matrix.map_mul, ← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]
    simp
  rw [alg _ _ _ _ _ r1 g1]
  exact q2_neg (q2_mul_right (q2_mul_left _ h) _)

/-- **Premier ordre.** `ρ̄(w) P − P m̄(w)` est nul modulo `x²`, pour tout mot `w`. -/
theorem first_order (w : Word) : Q2 ((rep u7 w).1 * P7 - P7 * Gb w) := by
  induction w using FreeGroup.induction_on with
  | one => intro i j; simp [Gb]
  | of b => cases b; exact fo_S; exact fo_T
  | inv_of b hb => exact fo_inv _ hb
  | mul x y hx hy =>
    have e : (rep u7 (x * y)).1 * P7 - P7 * Gb (x * y) =
        (rep u7 x).1 * ((rep u7 y).1 * P7 - P7 * Gb y) + ((rep u7 x).1 * P7 - P7 * Gb x) * Gb y := by
      rw [Gb, Gb, Gb, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
        Matrix.map_mul]
      simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc]; abel
    rw [e]; exact q2_add (q2_mul_left _ hy) (q2_mul_right hx _)

/-- La colonne `ρ̄(w) e₁` : `(a, b + c, d − a)` et `(c, d − a, −b − c)` modulo `x²`-termes, avec `m w = (a, b; c, d)`. -/
theorem col (w : Word) : ∃ δ0 δ1 : R7, δ0.a = 0 ∧ δ0.b = 0 ∧ δ1.a = 0 ∧ δ1.b = 0 ∧
    (rep u7 w).1 0 0 = ⟨((m w).1 0 0 : ZMod 7), ((m w).1 0 1 : ZMod 7) + ((m w).1 1 0 : ZMod 7),
      ((m w).1 1 1 : ZMod 7) - ((m w).1 0 0 : ZMod 7)⟩ + δ0 ∧
    (rep u7 w).1 1 0 = ⟨((m w).1 1 0 : ZMod 7), ((m w).1 1 1 : ZMod 7) - ((m w).1 0 0 : ZMod 7),
      -((m w).1 0 1 : ZMod 7) - ((m w).1 1 0 : ZMod 7)⟩ + δ1 := by
  have hq := q2_mul_right (first_order w) P7'
  have e : ((rep u7 w).1 * P7 - P7 * Gb w) * P7' = (rep u7 w).1 - P7 * Gb w * P7' := by
    rw [Matrix.sub_mul, Matrix.mul_assoc, P7_inv, Matrix.mul_one]
  rw [e] at hq
  have h00 : (P7 * Gb w * P7') 0 0 = ⟨((m w).1 0 0 : ZMod 7), ((m w).1 0 1 : ZMod 7) + ((m w).1 1 0 : ZMod 7),
      ((m w).1 1 1 : ZMod 7) - ((m w).1 0 0 : ZMod 7)⟩ := by
    simp only [Matrix.mul_apply, Fin.sum_univ_two, P7, P7', Gb, Matrix.map_apply]
    ext <;> simp [X] <;> ring
  have h10 : (P7 * Gb w * P7') 1 0 = ⟨((m w).1 1 0 : ZMod 7), ((m w).1 1 1 : ZMod 7) - ((m w).1 0 0 : ZMod 7),
      -((m w).1 0 1 : ZMod 7) - ((m w).1 1 0 : ZMod 7)⟩ := by
    simp only [Matrix.mul_apply, Fin.sum_univ_two, P7, P7', Gb, Matrix.map_apply]
    ext <;> simp [X] <;> ring
  refine ⟨_, _, (hq 0 0).1, (hq 0 0).2, (hq 1 0).1, (hq 1 0).2, ?_, ?_⟩
  · rw [Matrix.sub_apply, ← h00, add_sub_cancel]
  · rw [Matrix.sub_apply, ← h10, add_sub_cancel]

/-! ## 4. Le mot des jumelles et sa réduction -/

abbrev M4 := R7 × R7 × R7 × R7
def mul4 (A B : M4) : M4 :=
  (A.1 * B.1 + A.2.1 * B.2.2.1, A.1 * B.2.1 + A.2.1 * B.2.2.2,
   A.2.2.1 * B.1 + A.2.2.2 * B.2.2.1, A.2.2.1 * B.2.1 + A.2.2.2 * B.2.2.2)
def toM (A : M4) : Matrix (Fin 2) (Fin 2) R7 := !![A.1, A.2.1; A.2.2.1, A.2.2.2]

theorem toM_mul (A B : M4) : toM A * toM B = toM (mul4 A B) := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, mul4, Matrix.mul_apply, Fin.sum_univ_two]

abbrev Z4 := ℤ × ℤ × ℤ × ℤ
def mulZ (A B : Z4) : Z4 :=
  (A.1 * B.1 + A.2.1 * B.2.2.1, A.1 * B.2.1 + A.2.1 * B.2.2.2,
   A.2.2.1 * B.1 + A.2.2.2 * B.2.2.1, A.2.2.1 * B.2.1 + A.2.2.2 * B.2.2.2)
def toMZ (A : Z4) : Matrix (Fin 2) (Fin 2) ℤ := !![A.1, A.2.1; A.2.2.1, A.2.2.2]

theorem toMZ_mul (A B : Z4) : toMZ A * toMZ B = toMZ (mulZ A B) := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toMZ, mulZ, Matrix.mul_apply, Fin.sum_univ_two]

def g7 : Bool × Bool → M4
  | (false, true) => (0, -1, 1, 0)
  | (false, false) => (0, 1, -1, 0)
  | (true, true) => (U3, 1, 0, U7)
  | (true, false) => (U7, -1, 0, U3)

def gZ : Bool × Bool → Z4
  | (false, true) => (0, -1, 1, 0)
  | (false, false) => (0, 1, -1, 0)
  | (true, true) => (1, 1, 0, 1)
  | (true, false) => (1, -1, 0, 1)

def ev7 : List (Bool × Bool) → M4
  | [] => (1, 0, 0, 1)
  | x :: L => mul4 (g7 x) (ev7 L)

def evZ : List (Bool × Bool) → Z4
  | [] => (1, 0, 0, 1)
  | x :: L => mulZ (gZ x) (evZ L)

def wd : Bool × Bool → Word
  | (b, true) => FreeGroup.of b
  | (b, false) => (FreeGroup.of b)⁻¹

def wordOf (L : List (Bool × Bool)) : Word := (L.map wd).prod

theorem rep_wd (x : Bool × Bool) : (rep u7 (wd x)).1 = toM (g7 x) := by
  rcases x with ⟨_ | _, _ | _⟩
  · change (rep u7 wS⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repS7]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toM, g7]
  · change (rep u7 wS).1 = _
    rw [repS7]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, g7]
  · change (rep u7 wT⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repT7]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toM, g7]
  · change (rep u7 wT).1 = _
    rw [repT7]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, g7]

theorem m_wd (x : Bool × Bool) : (m (wd x)).1 = toMZ (gZ x) := by
  rcases x with ⟨_ | _, _ | _⟩
  · change (m wS⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, m_S]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toMZ, gZ, matS]
  · change (m wS).1 = _
    rw [m_S]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toMZ, gZ, matS]
  · change (m wT⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, m_T]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toMZ, gZ, matT]
  · change (m wT).1 = _
    rw [m_T]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toMZ, gZ, matT]

theorem rep_wordOf : ∀ L : List (Bool × Bool), (rep u7 (wordOf L)).1 = toM (ev7 L)
  | [] => by
    change (rep u7 1).1 = _
    rw [map_one]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl
  | x :: L => by
    have e : wordOf (x :: L) = wd x * wordOf L := by simp [wordOf]
    rw [e, map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_wd, rep_wordOf L, toM_mul]; rfl

theorem m_wordOf : ∀ L : List (Bool × Bool), (m (wordOf L)).1 = toMZ (evZ L)
  | [] => by
    change (m 1).1 = _
    rw [map_one]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl
  | x :: L => by
    have e : wordOf (x :: L) = wd x * wordOf L := by simp [wordOf]
    rw [e, map_mul, Matrix.SpecialLinearGroup.coe_mul, m_wd, m_wordOf L, toMZ_mul]; rfl

/-- Un mot pour `h = E W`, avec `E = (−575, −232; −518, −209)` (jumelles (1,9,11,2,2)). -/
def L0 : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (false, true), (false, true), (true, true), (true, true)]

theorem evZ_L0 : evZ L0 = (-232, -575, -209, -518) := by decide +kernel

theorem ev7_L0 : ev7 L0 = (⟨6, 0, 6⟩, ⟨6, 1, 0⟩, ⟨1, 1, 3⟩, ⟨0, 0, 2⟩) := by decide +kernel

local notation "Wm" => (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)
local notation "Etw" => (!![-575, -232; -518, -209] : Matrix (Fin 2) (Fin 2) ℤ)

/-- `ρ̄(h)` pour tout mot `h` de matrice `E W`. -/
theorem rep_h (h : Word) (hE : (m h).1 * Wm = Etw) : (rep u7 h).1 = toM (ev7 L0) := by
  have hW : Wm * Wm = 1 := by ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  have e1 : (m h).1 = Etw * Wm := by rw [← hE, Matrix.mul_assoc, hW, Matrix.mul_one]
  have e2 : m h = m (wordOf L0) := by
    apply Subtype.ext; rw [e1, m_wordOf, evZ_L0]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toMZ, Matrix.mul_apply, Fin.sum_univ_two]
  rw [rep_congr u7 h (wordOf L0) e2, rep_wordOf]

/-! ## 5. `π₇(D)` -/

def K7 : R7 := U3 - U7

/-- `det(M v, w)` avec `M = (p, q; r, s) K̄₀ − 1`, `K̄₀ = (u − u⁻¹, 1; 1, −(u − u⁻¹))`. -/
def Fx (p q r s v0 v1 w0 w1 : R7) : R7 :=
  ((p * K7 + q - 1) * v0 + (p - q * K7) * v1) * w1 - ((r * K7 + s) * v0 + (r - s * K7 - 1) * v1) * w0

theorem pi7_DL (h g g' : Word) :
    pi7 (Mirror.DL h g g') = Fx ((rep u7 h).1 0 0) ((rep u7 h).1 0 1) ((rep u7 h).1 1 0) ((rep u7 h).1 1 1)
      ((rep u7 g).1 0 0) ((rep u7 g).1 1 0) ((rep u7 g').1 0 0) ((rep u7 g').1 1 0) := by
  simp only [← Golden.map_rep uL pi7 u7 pi7_U]
  simp only [Mirror.DL, Seeds.ML, Palindrome.K0L, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.sub_apply, Matrix.one_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, ite_true, ite_false]
  simp only [map_sub, map_mul, map_add, map_one, map_zero, map_neg, pi7_U, pi7_V, u7_val, u7_inv_val]
  simp
  unfold Fx K7; ring

/-- Les termes en `x²` des colonnes n'interviennent que par leur coefficient constant. -/
theorem pert (p q r s v0 v1 w0 w1 δ0 δ1 ε0 ε1 : R7) (h1 : δ0.a = 0) (h2 : δ0.b = 0) (h3 : δ1.a = 0)
    (h4 : δ1.b = 0) (h5 : ε0.a = 0) (h6 : ε0.b = 0) (h7 : ε1.a = 0) (h8 : ε1.b = 0) :
    (Fx p q r s (v0 + δ0) (v1 + δ1) (w0 + ε0) (w1 + ε1)).c = (Fx p q r s v0 v1 w0 w1).c
      + (((p.a * K7.a + q.a - 1) * δ0.c + (p.a - q.a * K7.a) * δ1.c) * w1.a
          - ((r.a * K7.a + s.a) * δ0.c + (r.a - s.a * K7.a - 1) * δ1.c) * w0.a)
      + (((p.a * K7.a + q.a - 1) * v0.a + (p.a - q.a * K7.a) * v1.a) * ε1.c
          - ((r.a * K7.a + s.a) * v0.a + (r.a - s.a * K7.a - 1) * v1.a) * ε0.c) := by
  simp only [Fx, mul_c, mul_b, mul_a, add_c, add_b, add_a, sub_c, sub_b, sub_a, one_a, one_b, one_c,
    h1, h2, h3, h4, h5, h6, h7, h8]
  ring

/-! ## 6. Le noyau fini (1 764 cas admissibles) -/

/-- Avec `f = (a, c)`, `f' = (a', c')` mod 7 : `(E − 1) f ≡ 0` s'écrit `5a + 6c = 0`, `(E + 1) f' ≡ 0` s'écrit `c' = 0`. -/
theorem core7 : ∀ a c : ZMod 7, 5 * a + 6 * c = 0 → ∀ b d : ZMod 7, a * d - b * c = 1 →
    ∀ a' c' : ZMod 7, c' = 0 → ∀ b' d' : ZMod 7, a' * d' - b' * c' = 1 →
    (Fx ⟨6, 0, 6⟩ ⟨6, 1, 0⟩ ⟨1, 1, 3⟩ ⟨0, 0, 2⟩ ⟨a, b + c, d - a⟩ ⟨c, d - a, -b - c⟩
      ⟨a', b' + c', d' - a'⟩ ⟨c', d' - a', -b' - c'⟩).c * (a' * c - c' * a) = 2 - 4 * (a' * c - c' * a) ^ 2 := by
  decide +kernel

/-- Contrôle : le noyau n'est pas vide (des données mod 7 admissibles existent, avec `n = ±2` et `n ≠ ±2`). -/
theorem core7_nonvacuous : (∃ a c b d a' c' b' d' : ZMod 7, 5 * a + 6 * c = 0 ∧ a * d - b * c = 1 ∧ c' = 0 ∧
      a' * d' - b' * c' = 1 ∧ a' * c - c' * a = 1) ∧
    (∃ a c b d a' c' b' d' : ZMod 7, 5 * a + 6 * c = 0 ∧ a * d - b * c = 1 ∧ c' = 0 ∧
      a' * d' - b' * c' = 1 ∧ a' * c - c' * a = 2) :=
  ⟨⟨3, 1, 6, 0, 1, 0, 0, 1, by decide⟩, ⟨3, 1, 6, 0, 2, 0, 0, 4, by decide⟩⟩

/-! ## 7. Assemblage -/

theorem K7_a : K7.a = 0 := rfl

/-- **Loi mod 7 des jumelles, de bout en bout.** Soit `h` un mot de matrice `E W`, avec
`E = (−575, −232; −518, −209)` (jumelles (1,9,11,2,2), `m = 28`, `W = (0, 1; 1, 0)`), et `(c, c')` admissible :
`(E − 1) f = 28 f'`, où `f = m(g) e₁`, `f' = m(g') e₁`. Si `D_c = DL h g g' = (u − 1)² Q`, alors, avec
`n = det(f', f)`, on a `d₂ · n ≡ 2 − 4 n²  (mod 7)`, où `d₂ = Q(1)`. -/
theorem d2_mod7 (h g g' : Word) (hE : (m h).1 * Wm = Etw)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) :
    ((evL Q : ℤ) : ZMod 7) * (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 : ℤ) : ZMod 7)
      = 2 - 4 * (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 : ℤ) : ZMod 7) ^ 2 := by
  rw [hE] at hadm
  have e1 : (-576) * (m g).1 0 0 + (-232) * (m g).1 1 0 = 28 * (m g').1 0 0 := by
    have := congrFun hadm 0
    simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at this; linear_combination this
  have e2 : (-518) * (m g).1 0 0 + (-210) * (m g).1 1 0 = 28 * (m g').1 1 0 := by
    have := congrFun hadm 1
    simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at this; linear_combination this
  have k1 : 5 * (m g).1 0 0 + 6 * (m g).1 1 0 = 7 * (4 * (m g').1 0 0 + 83 * (m g).1 0 0 + 34 * (m g).1 1 0) := by
    linear_combination e1
  -- la seconde relation (Cayley–Hamilton pour `E`), divisée par 28
  have e3 : 232 * (m g').1 1 0 = 210 * (m g').1 0 0 + 28 * (m g).1 0 0 := by
    apply mul_left_cancel₀ (show (28 : ℤ) ≠ 0 by norm_num)
    linear_combination 210 * e1 - 232 * e2
  have k2 : (m g').1 1 0 = 7 * (30 * (m g').1 0 0 + 4 * (m g).1 0 0 - 33 * (m g').1 1 0) := by
    linear_combination e3
  have z7 : ((7 : ℤ) : ZMod 7) = 0 := by decide
  have hE1 : 5 * ((m g).1 0 0 : ZMod 7) + 6 * ((m g).1 1 0 : ZMod 7) = 0 := by
    have := congrArg (Int.cast : ℤ → ZMod 7) k1
    rw [Int.cast_mul (7 : ℤ), z7, zero_mul] at this; push_cast at this; exact this
  have hc' : ((m g').1 1 0 : ZMod 7) = 0 := by
    have := congrArg (Int.cast : ℤ → ZMod 7) k2
    rw [Int.cast_mul (7 : ℤ), z7, zero_mul] at this; exact this
  have hdet : ((m g).1 0 0 : ZMod 7) * ((m g).1 1 1 : ZMod 7) - ((m g).1 0 1 : ZMod 7) * ((m g).1 1 0 : ZMod 7) = 1 := by
    have := (m g).2; rw [Matrix.det_fin_two] at this
    have := congrArg (Int.cast : ℤ → ZMod 7) this; push_cast at this; exact this
  have hdet' : ((m g').1 0 0 : ZMod 7) * ((m g').1 1 1 : ZMod 7) - ((m g').1 0 1 : ZMod 7) * ((m g').1 1 0 : ZMod 7) = 1 := by
    have := (m g').2; rw [Matrix.det_fin_two] at this
    have := congrArg (Int.cast : ℤ → ZMod 7) this; push_cast at this; exact this
  have key := core7 _ _ hE1 _ _ hdet _ _ hc' _ _ hdet'
  obtain ⟨δ0, δ1, h1, h2, h3, h4, hv0, hv1⟩ := col g
  obtain ⟨ε0, ε1, h5, h6, h7, h8, hw0, hw1⟩ := col g'
  have hD := pi7_sq Q
  rw [← hQ, pi7_DL, rep_h h hE, ev7_L0, hv0, hv1, hw0, hw1,
    pert _ _ _ _ _ _ _ _ _ _ _ _ h1 h2 h3 h4 h5 h6 h7 h8] at hD
  simp only [toM, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, K7_a] at hD
  rw [← hD]; push_cast
  linear_combination key + ((5 * δ0.c + 6 * δ1.c) * (((m g').1 0 0 : ZMod 7) * ((m g).1 1 0 : ZMod 7)
    - ((m g').1 1 0 : ZMod 7) * ((m g).1 0 0 : ZMod 7))) * hc'
    + (ε1.c * (((m g').1 0 0 : ZMod 7) * ((m g).1 1 0 : ZMod 7)
    - ((m g').1 1 0 : ZMod 7) * ((m g).1 0 0 : ZMod 7))) * hE1

theorem tab7 : ∀ d x : ZMod 7, d * x = 2 - 4 * x ^ 2 → ((d = 0 ↔ x = 2 ∨ x = -2) ∧ x ≠ 0) := by
  decide

theorem inv7 (d x : ZMod 7) (hx : x ≠ 0) (hdx : d * x = 2 - 4 * x ^ 2) : d = 2 * x⁻¹ - 4 * x := by
  have ex : ∀ x : ZMod 7, x ≠ 0 → ∃ y : ZMod 7, x * y = 1 := by decide
  obtain ⟨y, hy⟩ := ex x hx
  have hx' : x * x⁻¹ = 1 := by rw [ZMod.inv_eq_of_mul_eq_one 7 x y hy]; exact hy
  calc d = d * (x * x⁻¹) := by rw [hx', mul_one]
    _ = (d * x) * x⁻¹ := by ring
    _ = (2 - 4 * x ^ 2) * x⁻¹ := by rw [hdx]
    _ = 2 * x⁻¹ - 4 * x * (x * x⁻¹) := by ring
    _ = 2 * x⁻¹ - 4 * x := by rw [hx', mul_one]

/-- **Conséquence pour la recherche lointaine** : `d₂ ≡ 0 (mod 7)` si et seulement si `n ≡ ±2 (mod 7)` ;
`n ≢ 0 (mod 7)` toujours ; et `d₂ ≡ 2 n⁻¹ − 4 n (mod 7)`. -/
theorem d2_mod7_table (h g g' : Word) (hE : (m h).1 * Wm = Etw)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) :
    let n : ZMod 7 := (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 : ℤ) : ZMod 7)
    (((evL Q : ℤ) : ZMod 7) = 0 ↔ n = 2 ∨ n = -2) ∧ n ≠ 0 ∧ ((evL Q : ℤ) : ZMod 7) = 2 * n⁻¹ - 4 * n := by
  intro n
  have e := d2_mod7 h g g' hE hadm Q hQ
  have t := tab7 _ _ e
  exact ⟨t.1, t.2, inv7 _ _ t.2 e⟩

/-- **Non-annulation** : si `n = det(f′, f) ≢ ±2 (mod 7)`, alors `d₂ = Q(1) ≠ 0`. -/
theorem d2_ne_zero_of_mod7 (h g g' : Word) (hE : (m h).1 * Wm = Etw)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q)
    (hn : ¬ ((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 ≡ 2 [ZMOD 7]))
    (hn' : ¬ ((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 ≡ -2 [ZMOD 7])) : evL Q ≠ 0 := by
  intro h0
  have t := (d2_mod7_table h g g' hE hadm Q hQ).1
  rw [h0, Int.cast_zero] at t
  rcases t.mp rfl with e | e
  · apply hn; apply Int.ModEq.symm; rw [Int.modEq_iff_dvd]
    have : (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 - 2 : ℤ) : ZMod 7) = 0 := by
      rw [Int.cast_sub, e]; norm_num
    exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 7).mp this
  · apply hn'; apply Int.ModEq.symm; rw [Int.modEq_iff_dvd]
    have : (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 - (-2) : ℤ) : ZMod 7) = 0 := by
      rw [Int.cast_sub, e]; norm_num
    exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 7).mp this

/-- Version « niveau » : si `d₂ = 240 k`, alors `k ≡ n⁻¹ − 2n (mod 7)` (table de LV : n ≡ 1,…,6 ↦ k ≡ 6,0,6,1,0,1). -/
theorem level_mod7 (h g g' : Word) (hE : (m h).1 * Wm = Etw)
    (hadm : ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0]))
    (Q : LP) (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) (k : ℤ) (hk : evL Q = 240 * k) :
    let n : ZMod 7 := (((m g').1 0 0 * (m g).1 1 0 - (m g').1 1 0 * (m g).1 0 0 : ℤ) : ZMod 7)
    (k : ZMod 7) = n⁻¹ - 2 * n := by
  intro n
  have t := (d2_mod7_table h g g' hE hadm Q hQ).2.2
  have t' : (240 : ZMod 7) * (k : ZMod 7) = 2 * n⁻¹ - 4 * n := by rw [← t, hk]; push_cast; ring
  have h7 : (7 : ZMod 7) = 0 := by decide
  linear_combination 4 * t' + (-137 * (k : ZMod 7) + n⁻¹ - 2 * n) * h7

/-- Contrôle : la table de LV (`n ≡ 1, …, 6 ↦ k ≡ 6, 0, 6, 1, 0, 1`). -/
theorem lv_table : ((1 : ZMod 7)⁻¹ - 2 * 1 = 6) ∧ ((2 : ZMod 7)⁻¹ - 2 * 2 = 0) ∧ ((3 : ZMod 7)⁻¹ - 2 * 3 = 6) ∧
    ((4 : ZMod 7)⁻¹ - 2 * 4 = 1) ∧ ((5 : ZMod 7)⁻¹ - 2 * 5 = 0) ∧ ((6 : ZMod 7)⁻¹ - 2 * 6 = 1) := by
  have i2 : (2 : ZMod 7)⁻¹ = 4 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  have i3 : (3 : ZMod 7)⁻¹ = 5 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  have i4 : (4 : ZMod 7)⁻¹ = 2 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  have i5 : (5 : ZMod 7)⁻¹ = 3 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  have i6 : (6 : ZMod 7)⁻¹ = 6 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  have i1 : (1 : ZMod 7)⁻¹ = 1 := ZMod.inv_eq_of_mul_eq_one 7 _ _ (by decide)
  rw [i1, i2, i3, i4, i5, i6]; decide

end L7
end Obstruction

#print axioms Obstruction.L7.first_order
#print axioms Obstruction.L7.core7
#print axioms Obstruction.L7.d2_mod7
#print axioms Obstruction.L7.d2_mod7_table
#print axioms Obstruction.L7.d2_ne_zero_of_mod7
#print axioms Obstruction.L7.level_mod7
#print axioms Obstruction.L7.lv_table
