import L7Mod7
import DoubleZero

/-!
# Familles de l'agent GAP pour les jumelles (agent GAP-LEAN)

Classe des jumelles : `h` mot de matrice `E W`, `E = (−575, −232; −518, −209)`, `W = (0, 1; 1, 0)` ; couple
admissible `(g, g′)` : `(E − 1) m(g) e₁ = 28 m(g′) e₁` (`Adm`) ; `D = DL h g g′ = (u − 1)² Q`, `d₂ = Q(1) = evL Q`.
Coordonnées de GAP : `f = m(g) e₁ = C (z, Y)`, `C = (14, 101; 0, 1)`, `x = z/Y`.

Méthode : réduction de `ℤ[u^±]` modulo `(u − 1)³` (anneau `R₃(ℤ) = ℤ[x]/x³`, `u ↦ 1 + x`, `piZ`) ; le coefficient
de `x²` de `π((u − 1)² Q)` est `Q(1)` (`piZ_sq`). Les matrices `ρ̄` de mots fixés sont calculées par `decide +kernel`.

**(A) La suite infinie de quasi-zéros** `x_j = [−8; 1, 6, 2, (1, 1, 2, 1, 2, 2)ʲ]` (`v_j = gᶻʲ (−107, 15)`,
`gᶻ = M_P M_w M_P⁻¹`, `gz_pow`).
* `d2_invariant` : pour `a`, `a′` de matrices `G₂ = C gᶻ² C⁻¹ = (2515, 684; 2276, 619)` et
  `G₂′ = (174271, −189968; 156996, −171137)`, et **tous** mots `g`, `g′` : `d₂(ag, a′g′) = d₂(g, g′)`.
  Preuve : la forme bilinéaire `(v, w) ↦ det(M v, w)` est invariante **exactement** modulo `(u − 1)³` sous
  `(ρ̄(G₂), ρ̄(G₂′))` (quatre identités dans `R₃(ℤ)`, `inv_bil`). C'est « g² ∈ K » de GAP, sans passer par MF.
* `near_miss_even` / `near_miss_odd` : pour tout `i : ℕ`, `(aⁱ g₀, a′ⁱ g₀′)` et `(aⁱ g₁, a′ⁱ g₁′)` sont admissibles,
  et `d₂ = 1680`, resp. `d₂ = −1680`.
* `point_even` / `point_odd` : `m(aⁱ g₀) e₁ = C gᶻ²ⁱ v₀` et `m(aⁱ g₁) e₁ = C gᶻ²ⁱ⁺¹ v₀` : ce sont bien les points `x_j`.

**(B) Les familles** `[−8; 1, 3, t]` (`t ≡ 4, 8 mod 14`) et `[−8; 1, 6, t]` (`t ≡ 2, 12 mod 14`), `t = t₀ + 14k`,
`k ∈ ℤ` (`g(k) = w_M T^{sk} w_N`, `point_*`, `cf13`, `cf16`).
* `val_*` : `d₂ = 10t³ − 750t² + 5780t − 13440` (`t ≡ 4`), `… + 20160` (`t ≡ 8`), `1590t³ − 6510t² + 4140t + 6720`
  (`t ≡ 2, 12`), pour tout `k : ℤ` (calcul symbolique de `ρ̄(Tⁿ)` modulo `x³` sur `ℚ`, `rep_Tq`).
* `family_*` : de plus `|d₂| ≥ 1680` et `|d₂| ∉ {2, …, 8} · 1680` ; `bound_*` : `|d₂| ≥ 9 · 1680` pour `k ≠ 0`.
-/

namespace Obstruction
namespace GapFam
open Matrix Golden

/-! ## 1. L'anneau `R₃(α) = α[x]/x³` -/

@[ext] structure R3 (α : Type) where
  a : α
  b : α
  c : α
deriving DecidableEq

section Ring
variable {α : Type} [CommRing α]

instance : Zero (R3 α) := ⟨⟨0, 0, 0⟩⟩
instance : One (R3 α) := ⟨⟨1, 0, 0⟩⟩
instance : Add (R3 α) := ⟨fun p q => ⟨p.a + q.a, p.b + q.b, p.c + q.c⟩⟩
instance : Neg (R3 α) := ⟨fun p => ⟨-p.a, -p.b, -p.c⟩⟩
instance : Sub (R3 α) := ⟨fun p q => ⟨p.a - q.a, p.b - q.b, p.c - q.c⟩⟩
instance : Mul (R3 α) := ⟨fun p q => ⟨p.a * q.a, p.a * q.b + p.b * q.a, p.a * q.c + p.b * q.b + p.c * q.a⟩⟩
instance : NatCast (R3 α) := ⟨fun n => ⟨n, 0, 0⟩⟩
instance : IntCast (R3 α) := ⟨fun n => ⟨n, 0, 0⟩⟩

@[simp] theorem zero_a : (0 : R3 α).a = 0 := rfl
@[simp] theorem zero_b : (0 : R3 α).b = 0 := rfl
@[simp] theorem zero_c : (0 : R3 α).c = 0 := rfl
@[simp] theorem one_a : (1 : R3 α).a = 1 := rfl
@[simp] theorem one_b : (1 : R3 α).b = 0 := rfl
@[simp] theorem one_c : (1 : R3 α).c = 0 := rfl
@[simp] theorem add_a (p q : R3 α) : (p + q).a = p.a + q.a := rfl
@[simp] theorem add_b (p q : R3 α) : (p + q).b = p.b + q.b := rfl
@[simp] theorem add_c (p q : R3 α) : (p + q).c = p.c + q.c := rfl
@[simp] theorem neg_a (p : R3 α) : (-p).a = -p.a := rfl
@[simp] theorem neg_b (p : R3 α) : (-p).b = -p.b := rfl
@[simp] theorem neg_c (p : R3 α) : (-p).c = -p.c := rfl
@[simp] theorem sub_a (p q : R3 α) : (p - q).a = p.a - q.a := rfl
@[simp] theorem sub_b (p q : R3 α) : (p - q).b = p.b - q.b := rfl
@[simp] theorem sub_c (p q : R3 α) : (p - q).c = p.c - q.c := rfl
@[simp] theorem mul_a (p q : R3 α) : (p * q).a = p.a * q.a := rfl
@[simp] theorem mul_b (p q : R3 α) : (p * q).b = p.a * q.b + p.b * q.a := rfl
@[simp] theorem mul_c (p q : R3 α) : (p * q).c = p.a * q.c + p.b * q.b + p.c * q.a := rfl
@[simp] theorem nat_a (n : ℕ) : (n : R3 α).a = n := rfl
@[simp] theorem nat_b (n : ℕ) : (n : R3 α).b = 0 := rfl
@[simp] theorem nat_c (n : ℕ) : (n : R3 α).c = 0 := rfl
@[simp] theorem int_a (n : ℤ) : (n : R3 α).a = n := rfl
@[simp] theorem int_b (n : ℤ) : (n : R3 α).b = 0 := rfl
@[simp] theorem int_c (n : ℤ) : (n : R3 α).c = 0 := rfl

instance : CommRing (R3 α) where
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

/-- `u = 1 + x` et `u⁻¹ = 1 − x + x²`. -/
def U3 : R3 α := ⟨1, 1, 0⟩
def U7 : R3 α := ⟨1, -1, 1⟩
theorem U37 : (U3 : R3 α) * U7 = 1 := by ext <;> simp [U3, U7]
theorem U73 : (U7 : R3 α) * U3 = 1 := by ext <;> simp [U3, U7]
def uR : (R3 α)ˣ := ⟨U3, U7, U37, U73⟩
theorem uR_val : ((uR : (R3 α)ˣ) : R3 α) = U3 := rfl
theorem uR_inv_val : (((uR : (R3 α)ˣ)⁻¹ : (R3 α)ˣ) : R3 α) = U7 := rfl

/-- `u − u⁻¹`. -/
def K3 : R3 α := U3 - U7

/-- `det(M v, w)` avec `M = (p, q; r, s) K̄₀ − 1`. -/
def Fx (p q r s v0 v1 w0 w1 : R3 α) : R3 α :=
  ((p * K3 + q - 1) * v0 + (p - q * K3) * v1) * w1 - ((r * K3 + s) * v0 + (r - s * K3 - 1) * v1) * w0

/-- Changement de coefficients. -/
def R3map {β : Type} [CommRing β] (f : α →+* β) : R3 α →+* R3 β where
  toFun p := ⟨f p.a, f p.b, f p.c⟩
  map_one' := by ext <;> simp
  map_mul' p q := by ext <;> simp
  map_zero' := by ext <;> simp
  map_add' p q := by ext <;> simp

end Ring

/-! ## 2. Réduction `π : ℤ[u^±] → R₃(ℤ)` -/

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))
local notation "RZ" => R3 ℤ

noncomputable def piZ : LP →+* RZ := LaurentPolynomial.eval₂ (Int.castRingHom RZ) uR

theorem piZ_U : piZ U = ((uR : RZˣ) : RZ) := by
  change LaurentPolynomial.eval₂ _ _ (LaurentPolynomial.T 1) = _
  rw [LaurentPolynomial.eval₂_T]; simp

theorem piZ_V : piZ V = (((uR : RZˣ)⁻¹ : RZˣ) : RZ) := by
  have h := congrArg piZ (Converse.UV)
  rw [map_mul, map_one, piZ_U] at h
  calc piZ V = (((uR : RZˣ)⁻¹ : RZˣ) : RZ) * (((uR : RZˣ) : RZ) * piZ V) := by
        rw [← mul_assoc, Units.inv_mul, one_mul]
    _ = _ := by rw [h, mul_one]

def cA : RZ →+* ℤ where
  toFun r := r.a
  map_one' := rfl
  map_mul' _ _ := rfl
  map_zero' := rfl
  map_add' _ _ := rfl

theorem cA_piZ (p : LP) : (piZ p).a = evL p := by
  change cA (piZ p) = _
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq => simp only [map_add, hp, hq]
  | C_mul_T n a =>
    have h1 : Units.map (cA : RZ →* ℤ) uR = 1 := Units.ext rfl
    have h2 : cA (((uR : RZˣ) ^ n : RZˣ) : RZ) = 1 := by
      change ((Units.map (cA : RZ →* ℤ) ((uR : RZˣ) ^ n) : ℤˣ) : ℤ) = 1
      rw [map_zpow, h1]; simp
    have h3 : evL (LaurentPolynomial.C a * LaurentPolynomial.T n) = a := by
      rw [evL, LaurentPolynomial.eval₂_C_mul_T]; simp
    rw [piZ, LaurentPolynomial.eval₂_C_mul_T, map_mul, h2, h3, mul_one]; rfl

/-- Le coefficient de `x²` de `π((u − 1)² Q)` est `Q(1)`. -/
theorem piZ_sq (Q : LP) : (piZ ((U - 1) ^ 2 * Q)).c = evL Q := by
  rw [← cA_piZ, map_mul, map_pow, map_sub, map_one, piZ_U, uR_val]
  simp [pow_two, U3]

theorem piZ_DL (h g g' : Word) :
    piZ (Mirror.DL h g g') = Fx ((rep uR h).1 0 0) ((rep uR h).1 0 1) ((rep uR h).1 1 0) ((rep uR h).1 1 1)
      ((rep uR g).1 0 0) ((rep uR g).1 1 0) ((rep uR g').1 0 0) ((rep uR g').1 1 0) := by
  simp only [← Golden.map_rep uL piZ uR piZ_U]
  simp only [Mirror.DL, Seeds.ML, Palindrome.K0L, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.sub_apply, Matrix.one_apply, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons, Matrix.head_fin_const, ite_true, ite_false]
  simp only [map_sub, map_mul, map_add, map_one, map_zero, map_neg, piZ_U, piZ_V, uR_val, uR_inv_val]
  simp
  unfold Fx K3; ring


/-! ## 3. Mots explicites et leur réduction -/

abbrev M4 := RZ × RZ × RZ × RZ
def mul4 (A B : M4) : M4 :=
  (A.1 * B.1 + A.2.1 * B.2.2.1, A.1 * B.2.1 + A.2.1 * B.2.2.2,
   A.2.2.1 * B.1 + A.2.2.2 * B.2.2.1, A.2.2.1 * B.2.1 + A.2.2.2 * B.2.2.2)
def toM (A : M4) : Matrix (Fin 2) (Fin 2) RZ := !![A.1, A.2.1; A.2.2.1, A.2.2.2]

theorem toM_mul (A B : M4) : toM A * toM B = toM (mul4 A B) := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, mul4, Matrix.mul_apply, Fin.sum_univ_two]

def g3 : Bool × Bool → M4
  | (false, true) => (0, -1, 1, 0)
  | (false, false) => (0, 1, -1, 0)
  | (true, true) => (U3, 1, 0, U7)
  | (true, false) => (U7, -1, 0, U3)

def ev3 : List (Bool × Bool) → M4
  | [] => (1, 0, 0, 1)
  | x :: L => mul4 (g3 x) (ev3 L)

theorem repS3 : (rep (uR : RZˣ) wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; rfl
theorem repT3 : (rep (uR : RZˣ) wT).1 = !![U3, 1; 0, U7] := by rw [rep_T]; rfl

theorem rep_wd3 (x : Bool × Bool) : (rep (uR : RZˣ) (L7.wd x)).1 = toM (g3 x) := by
  rcases x with ⟨_ | _, _ | _⟩
  · change (rep uR wS⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repS3]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toM, g3]
  · change (rep uR wS).1 = _
    rw [repS3]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, g3]
  · change (rep uR wT⁻¹).1 = _
    rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, repT3]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.adjugate_fin_two, toM, g3]
  · change (rep uR wT).1 = _
    rw [repT3]; ext i j : 1; fin_cases i <;> fin_cases j <;> simp [toM, g3]

theorem rep_wordOf3 : ∀ L : List (Bool × Bool), (rep (uR : RZˣ) (L7.wordOf L)).1 = toM (ev3 L)
  | [] => by
    change (rep uR 1).1 = _
    rw [map_one]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl
  | x :: L => by
    have e : L7.wordOf (x :: L) = L7.wd x * L7.wordOf L := by simp [L7.wordOf]
    rw [e, map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_wd3, rep_wordOf3 L, toM_mul]; rfl

theorem ev3_L0 : ev3 L7.L0 = (⟨-232, -784, -10508⟩, ⟨-575, -286, -24479⟩, ⟨-209, -286, -8019⟩, ⟨-518, 784, -21467⟩) := by
  decide +kernel

local notation "Wm" => (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ)
local notation "Etw" => (!![-575, -232; -518, -209] : Matrix (Fin 2) (Fin 2) ℤ)

theorem m_h (h : Word) (hE : (m h).1 * Wm = Etw) : m h = m (L7.wordOf L7.L0) := by
  have hW : Wm * Wm = 1 := by ext i j : 1; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  have e1 : (m h).1 = Etw * Wm := by rw [← hE, Matrix.mul_assoc, hW, Matrix.mul_one]
  apply Subtype.ext; rw [e1, L7.m_wordOf, L7.evZ_L0]
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [L7.toMZ, Matrix.mul_apply, Fin.sum_univ_two]

theorem rep_h3 (h : Word) (hE : (m h).1 * Wm = Etw) : (rep (uR : RZˣ) h).1 = toM (ev3 L7.L0) := by
  rw [rep_congr uR h (L7.wordOf L7.L0) (m_h h hE), rep_wordOf3]

/-- `π(D)` pour l'ADN des jumelles. -/
theorem piZ_DLh (h g g' : Word) (hE : (m h).1 * Wm = Etw) :
    piZ (Mirror.DL h g g') = Fx ⟨-232, -784, -10508⟩ ⟨-575, -286, -24479⟩ ⟨-209, -286, -8019⟩ ⟨-518, 784, -21467⟩
      ((rep uR g).1 0 0) ((rep uR g).1 1 0) ((rep uR g').1 0 0) ((rep uR g').1 1 0) := by
  rw [piZ_DL, rep_h3 h hE, ev3_L0]; rfl


/-! ## 4. Les mots utilisés (listes de lettres `(générateur, signe)`, `true` = `T`, `false` = `S`) -/

def L_G2 : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (false, true), (false, true)]
theorem ev3_G2 : ev3 L_G2 = (⟨2515, 2960, 114140⟩, ⟨684, -1896, 32490⟩, ⟨2276, -1896, 97206⟩, ⟨619, -2960, 32660⟩) := by decide +kernel
theorem evZ_G2 : L7.evZ L_G2 = (2515, 684, 2276, 619) := by decide +kernel

def L_G2p : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false)]
theorem ev3_G2p : ev3 L_G2p = (⟨174271, -32972, 14727598⟩, ⟨-189968, -345408, -16904504⟩, ⟨156996, -345408, 13306986⟩, ⟨-171137, 32972, -14580798⟩) := by decide +kernel
theorem evZ_G2p : L7.evZ L_G2p = (174271, -189968, 156996, -171137) := by decide +kernel

def L_M13 : List (Bool × Bool) := [(true, false), (false, true), (true, false), (true, false), (false, true), (false, true), (false, true)]
theorem ev3_M13 : ev3 L_M13 = (⟨-1, 1, -1⟩, ⟨-1, 2, -3⟩, ⟨2, 2, 1⟩, ⟨1, -1, 1⟩) := by decide +kernel
theorem evZ_M13 : L7.evZ L_M13 = (-1, -1, 2, 1) := by decide +kernel

def L_N13a : List (Bool × Bool) := [(true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (false, true), (false, true), (true, false)]
theorem ev3_N13a : ev3 L_N13a = (⟨12, -12, 58⟩, ⟨-5, -9, -14⟩, ⟨-7, -9, -23⟩, ⟨3, 12, 22⟩) := by decide +kernel
theorem evZ_N13a : L7.evZ L_N13a = (12, -5, -7, 3) := by decide +kernel

def L_N13b : List (Bool × Bool) := [(true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true)]
theorem ev3_N13b : ev3 L_N13b = (⟨20, -4, 190⟩, ⟨3, -21, 88⟩, ⟨-7, -21, -77⟩, ⟨-1, 4, -10⟩) := by decide +kernel
theorem evZ_N13b : L7.evZ L_N13b = (20, 3, -7, -1) := by decide +kernel

def L_M13p : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (false, true), (false, true)]
theorem ev3_M13p : ev3 L_M13p = (⟨8, 8, 84⟩, ⟨1, -7, 28⟩, ⟨7, -7, 63⟩, ⟨1, -8, 36⟩) := by decide +kernel
theorem evZ_M13p : L7.evZ L_M13p = (8, 1, 7, 1) := by decide +kernel

def L_N13pa : List (Bool × Bool) := [(false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (false, true), (false, true)]
theorem ev3_N13pa : ev3 L_N13pa = (⟨-3, -15, -34⟩, ⟨-1, -2, -1⟩, ⟨-14, -2, -77⟩, ⟨-5, 15, -50⟩) := by decide +kernel
theorem evZ_N13pa : L7.evZ L_N13pa = (-3, -1, -14, -5) := by decide +kernel

def L_N13pb : List (Bool × Bool) := [(true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false)]
theorem ev3_N13pb : ev3 L_N13pb = (⟨1, -14, 105⟩, ⟨0, 0, 0⟩, ⟨-14, 0, -455⟩, ⟨1, 14, 91⟩) := by decide +kernel
theorem evZ_N13pb : L7.evZ L_N13pb = (1, 0, -14, 1) := by decide +kernel

def L_M16 : List (Bool × Bool) := [(true, true), (false, true)]
theorem ev3_M16 : ev3 L_M16 = (⟨1, 0, 0⟩, ⟨-1, -1, 0⟩, ⟨1, -1, 1⟩, ⟨0, 0, 0⟩) := by decide +kernel
theorem evZ_M16 : L7.evZ L_M16 = (1, -1, 1, 0) := by decide +kernel

def L_N16a : List (Bool × Bool) := [(true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true)]
theorem ev3_N16a : ev3 L_N16a = (⟨15, 6, 155⟩, ⟨8, -16, 108⟩, ⟨-2, -16, -57⟩, ⟨-1, -6, -15⟩) := by decide +kernel
theorem evZ_N16a : L7.evZ L_N16a = (15, 8, -2, -1) := by decide +kernel

def L_N16b : List (Bool × Bool) := [(true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true)]
theorem ev3_N16b : ev3 L_N16b = (⟨85, 41, 25670⟩, ⟨43, -86, 13373⟩, ⟨-2, -86, -1807⟩, ⟨-1, -41, -820⟩) := by decide +kernel
theorem evZ_N16b : L7.evZ L_N16b = (85, 43, -2, -1) := by decide +kernel

def L_M16p : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (false, true), (false, true), (true, false)]
theorem ev3_M16p : ev3 L_M16p = (⟨-101, -81, -3490⟩, ⟨10, 110, 715⟩, ⟨-91, 110, -2985⟩, ⟨9, 81, 444⟩) := by decide +kernel
theorem evZ_M16p : L7.evZ L_M16p = (-101, 10, -91, 9) := by decide +kernel

def L_N16pa : List (Bool × Bool) := [(true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false)]
theorem ev3_N16pa : ev3 L_N16pa = (⟨4, -8, 22⟩, ⟨-1, -2, -1⟩, ⟨-7, -2, -21⟩, ⟨2, 8, 13⟩) := by decide +kernel
theorem evZ_N16pa : L7.evZ L_N16pa = (4, -1, -7, 2) := by decide +kernel

def L_N16pb : List (Bool × Bool) := [(true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (false, true), (false, true)]
theorem ev3_N16pb : ev3 L_N16pb = (⟨24, 0, 140⟩, ⟨7, -26, 83⟩, ⟨-7, -26, -57⟩, ⟨-2, 0, -1⟩) := by decide +kernel
theorem evZ_N16pb : L7.evZ L_N16pb = (24, 7, -7, -2) := by decide +kernel

def L_f17 : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false)]
theorem ev3_f17 : ev3 L_f17 = (⟨17, 7, 221⟩, ⟨-8, -24, -108⟩, ⟨15, -24, 188⟩, ⟨-7, -7, -56⟩) := by decide +kernel
theorem evZ_f17 : L7.evZ L_f17 = (17, -8, 15, -7) := by decide +kernel

def L_f17p : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (false, true), (false, true), (true, false)]
theorem ev3_f17p : ev3 L_f17p = (⟨-474, -306, -20969⟩, ⟨121, 583, 6193⟩, ⟨-427, 583, -18281⟩, ⟨109, 306, 4509⟩) := by decide +kernel
theorem evZ_f17p : L7.evZ L_f17p = (-474, 121, -427, 109) := by decide +kernel

def L_f947 : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false)]
theorem ev3_f947 : ev3 L_f947 = (⟨947, 615, 42406⟩, ⟨-242, -1166, -12507⟩, ⟨857, -1166, 36993⟩, ⟨-219, -615, -9130⟩) := by decide +kernel
theorem evZ_f947 : L7.evZ L_f947 = (947, -242, 857, -219) := by decide +kernel

def L_f947p : List (Bool × Bool) := [(true, true), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (true, false), (false, true), (true, false), (true, false), (false, true), (true, false)]
theorem ev3_f947p : ev3 L_f947p = (⟨-26582, -11458, -1577293⟩, ⟨12489, 37833, 748424⟩, ⟨-23947, 37833, -1397066⟩, ⟨11251, 11458, 604233⟩) := by decide +kernel
theorem evZ_f947p : L7.evZ L_f947p = (-26582, 12489, -23947, 11251) := by decide +kernel


/-! ## 5. (A) Une symétrie exacte de `d₂` : `ρ(G₂′)ᵀ B ρ(G₂) ≡ B  (mod (u − 1)³)` -/

/-- La forme bilinéaire `Fx` est invariante sous `(ρ̄(G₂), ρ̄(G₂′))` : quatre identités dans `R₃(ℤ)`. -/
theorem inv_bil (x0 x1 y0 y1 : RZ) :
    Fx ⟨-232, -784, -10508⟩ ⟨-575, -286, -24479⟩ ⟨-209, -286, -8019⟩ ⟨-518, 784, -21467⟩
      (⟨2515, 2960, 114140⟩ * x0 + ⟨684, -1896, 32490⟩ * x1) (⟨2276, -1896, 97206⟩ * x0 + ⟨619, -2960, 32660⟩ * x1)
      (⟨174271, -32972, 14727598⟩ * y0 + ⟨-189968, -345408, -16904504⟩ * y1)
      (⟨156996, -345408, 13306986⟩ * y0 + ⟨-171137, 32972, -14580798⟩ * y1)
    = Fx ⟨-232, -784, -10508⟩ ⟨-575, -286, -24479⟩ ⟨-209, -286, -8019⟩ ⟨-518, 784, -21467⟩ x0 x1 y0 y1 := by
  set p : RZ := ⟨-232, -784, -10508⟩
  set q : RZ := ⟨-575, -286, -24479⟩
  set r : RZ := ⟨-209, -286, -8019⟩
  set s : RZ := ⟨-518, 784, -21467⟩
  set A00 : RZ := ⟨2515, 2960, 114140⟩
  set A01 : RZ := ⟨684, -1896, 32490⟩
  set A10 : RZ := ⟨2276, -1896, 97206⟩
  set A11 : RZ := ⟨619, -2960, 32660⟩
  set B00 : RZ := ⟨174271, -32972, 14727598⟩
  set B01 : RZ := ⟨-189968, -345408, -16904504⟩
  set B10 : RZ := ⟨156996, -345408, 13306986⟩
  set B11 : RZ := ⟨-171137, 32972, -14580798⟩
  set b00 : RZ := -(r * K3 + s)
  set b01 : RZ := p * K3 + q - 1
  set b10 : RZ := -(r - s * K3 - 1)
  set b11 : RZ := p - q * K3
  have e00 : A00 * B00 * b00 + A00 * B10 * b01 + A10 * B00 * b10 + A10 * B10 * b11 = b00 := by decide +kernel
  have e01 : A00 * B01 * b00 + A00 * B11 * b01 + A10 * B01 * b10 + A10 * B11 * b11 = b01 := by decide +kernel
  have e10 : A01 * B00 * b00 + A01 * B10 * b01 + A11 * B00 * b10 + A11 * B10 * b11 = b10 := by decide +kernel
  have e11 : A01 * B01 * b00 + A01 * B11 * b01 + A11 * B01 * b10 + A11 * B11 * b11 = b11 := by decide +kernel
  unfold Fx
  linear_combination (x0 * y0) * e00 + (x0 * y1) * e01 + (x1 * y0) * e10 + (x1 * y1) * e11

theorem piZ_inv (h g g' a a' : Word) (hE : (m h).1 * Wm = Etw)
    (ha : m a = m (L7.wordOf L_G2)) (ha' : m a' = m (L7.wordOf L_G2p)) :
    piZ (Mirror.DL h (a * g) (a' * g')) = piZ (Mirror.DL h g g') := by
  rw [piZ_DLh _ _ _ hE, piZ_DLh _ _ _ hE, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul,
    Matrix.SpecialLinearGroup.coe_mul, rep_congr uR a _ ha, rep_congr uR a' _ ha', rep_wordOf3, rep_wordOf3,
    ev3_G2, ev3_G2p]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, toM, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons]
  exact inv_bil _ _ _ _

/-- **(A) Symétrie exacte.** Soit `h` un mot de matrice `E W` (jumelles), et `a`, `a'` des mots de matrices
`G₂ = (2515, 684; 2276, 619)` et `G₂′ = (174271, −189968; 156996, −171137)`. Pour **tous** mots `g`, `g'`, si
`D_{g,g'} = (u − 1)² Q` et `D_{ag, a'g'} = (u − 1)² Q₂`, alors `Q₂(1) = Q(1)`. -/
theorem d2_invariant (h g g' a a' : Word) (hE : (m h).1 * Wm = Etw)
    (ha : m a = m (L7.wordOf L_G2)) (ha' : m a' = m (L7.wordOf L_G2p)) (Q Q₂ : LP)
    (hQ : Mirror.DL h g g' = (U - 1) ^ 2 * Q) (hQ₂ : Mirror.DL h (a * g) (a' * g') = (U - 1) ^ 2 * Q₂) :
    evL Q₂ = evL Q := by
  have e := congrArg R3.c (piZ_inv h g g' a a' hE ha ha')
  rw [hQ, hQ₂, piZ_sq, piZ_sq] at e
  exact e


/-! ## 6. (A) La suite infinie de quasi-zéros `x_j = [−8; 1, 6, 2, (1, 1, 2, 1, 2, 2)ʲ]` -/

/-- La relation de partenaire `(E − 1) f = 28 f′`, `f = m(g) e₁`, `f′ = m(g′) e₁`. -/
def Adm (h g g' : Word) : Prop :=
  ((m h).1 * Wm - 1) *ᵥ ((m g).1 *ᵥ ![1, 0]) = (28 : ℤ) • ((m g').1 *ᵥ ![1, 0])

def G2m : Matrix (Fin 2) (Fin 2) ℤ := !![2515, 684; 2276, 619]
def G2pm : Matrix (Fin 2) (Fin 2) ℤ := !![174271, -189968; 156996, -171137]

noncomputable def aG : Word := L7.wordOf L_G2
noncomputable def aG' : Word := L7.wordOf L_G2p
noncomputable def g0 : Word := L7.wordOf L_f17
noncomputable def g0' : Word := L7.wordOf L_f17p
noncomputable def g1 : Word := L7.wordOf L_f947
noncomputable def g1' : Word := L7.wordOf L_f947p

theorem m_aG : (m aG).1 = G2m := by
  rw [aG, L7.m_wordOf, evZ_G2]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl
theorem m_aG' : (m aG').1 = G2pm := by
  rw [aG', L7.m_wordOf, evZ_G2p]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl

theorem ha_G : m aG = m (L7.wordOf L_G2) := by rw [aG]
theorem ha_G' : m aG' = m (L7.wordOf L_G2p) := by rw [aG']

theorem htr (h : Word) (hE : (m h).1 * Wm = Etw) : ((m h).1 * Wm).trace = -28 ^ 2 := by
  rw [hE]; norm_num [Matrix.trace_fin_two]

/-- `(E − 1) G₂ = G₂′ (E − 1)` : `(G₂, G₂′)` transporte les couples admissibles. -/
theorem comm_G2 : (Etw - 1) * G2m = G2pm * (Etw - 1) := by
  ext i j : 1; fin_cases i <;> fin_cases j <;> simp [G2m, G2pm, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

theorem adm_step (h g g' : Word) (hE : (m h).1 * Wm = Etw) (hadm : Adm h g g') : Adm h (aG * g) (aG' * g') := by
  unfold Adm at *; rw [hE] at *
  rw [map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, m_aG, m_aG']
  have key : ∀ v : Fin 2 → ℤ, (Etw - 1) *ᵥ (G2m *ᵥ v) = G2pm *ᵥ ((Etw - 1) *ᵥ v) := fun v => by
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, comm_G2]
  calc (Etw - 1) *ᵥ ((G2m * (m g).1) *ᵥ ![1, 0]) = G2pm *ᵥ ((Etw - 1) *ᵥ ((m g).1 *ᵥ ![1, 0])) := by
        rw [← Matrix.mulVec_mulVec, key]
    _ = G2pm *ᵥ ((28 : ℤ) • ((m g').1 *ᵥ ![1, 0])) := by rw [hadm]
    _ = (28 : ℤ) • ((G2pm * (m g').1) *ᵥ ![1, 0]) := by rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec]

theorem m_g0 : (m g0).1 *ᵥ ![1, 0] = ![17, 15] := by
  rw [g0, L7.m_wordOf, evZ_f17]; ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
theorem m_g0' : (m g0').1 *ᵥ ![1, 0] = ![-474, -427] := by
  rw [g0', L7.m_wordOf, evZ_f17p]; ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
theorem m_g1 : (m g1).1 *ᵥ ![1, 0] = ![947, 857] := by
  rw [g1, L7.m_wordOf, evZ_f947]; ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
theorem m_g1' : (m g1').1 *ᵥ ![1, 0] = ![-26582, -23947] := by
  rw [g1', L7.m_wordOf, evZ_f947p]; ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

theorem adm0 (h : Word) (hE : (m h).1 * Wm = Etw) : Adm h g0 g0' := by
  unfold Adm; rw [hE, m_g0, m_g0']
  ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> norm_num
theorem adm1 (h : Word) (hE : (m h).1 * Wm = Etw) : Adm h g1 g1' := by
  unfold Adm; rw [hE, m_g1, m_g1']
  ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> norm_num

theorem val0 (h : Word) (hE : (m h).1 * Wm = Etw) (Q : LP) (hQ : Mirror.DL h g0 g0' = (U - 1) ^ 2 * Q) :
    evL Q = 1680 := by
  have e := congrArg R3.c (piZ_DLh h g0 g0' hE)
  rw [hQ, piZ_sq, g0, g0', rep_wordOf3, rep_wordOf3, ev3_f17, ev3_f17p] at e
  rw [e]
  simp only [toM, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons]
  decide +kernel

theorem val1 (h : Word) (hE : (m h).1 * Wm = Etw) (Q : LP) (hQ : Mirror.DL h g1 g1' = (U - 1) ^ 2 * Q) :
    evL Q = -1680 := by
  have e := congrArg R3.c (piZ_DLh h g1 g1' hE)
  rw [hQ, piZ_sq, g1, g1', rep_wordOf3, rep_wordOf3, ev3_f947, ev3_f947p] at e
  rw [e]
  simp only [toM, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons]
  decide +kernel

/-- Récurrence commune : si `(g, g′)` est admissible de niveau `d`, alors `(aⁱ g, a′ⁱ g′)` aussi, pour tout `i`. -/
theorem orbit_const (h g g' : Word) (hE : (m h).1 * Wm = Etw) (hadm : Adm h g g') (d : ℤ)
    (hd : ∀ Q : LP, Mirror.DL h g g' = (U - 1) ^ 2 * Q → evL Q = d) :
    ∀ i : ℕ, Adm h (aG ^ i * g) (aG' ^ i * g') ∧
      ∃ Q : LP, Mirror.DL h (aG ^ i * g) (aG' ^ i * g') = (U - 1) ^ 2 * Q ∧ evL Q = d := by
  intro i
  induction i with
  | zero =>
    simp only [pow_zero, one_mul]
    obtain ⟨Q, hQ⟩ := DoubleZero.DL_double h g g' 28 (by norm_num) (htr h hE) hadm
    exact ⟨hadm, Q, hQ, hd Q hQ⟩
  | succ i ih =>
    obtain ⟨hadm', Q, hQ, hv⟩ := ih
    have e1 : aG ^ (i + 1) * g = aG * (aG ^ i * g) := by rw [pow_succ', mul_assoc]
    have e2 : aG' ^ (i + 1) * g' = aG' * (aG' ^ i * g') := by rw [pow_succ', mul_assoc]
    rw [e1, e2]
    have hadm'' := adm_step h _ _ hE hadm'
    obtain ⟨Q₂, hQ₂⟩ := DoubleZero.DL_double h _ _ 28 (by norm_num) (htr h hE) hadm''
    exact ⟨hadm'', Q₂, hQ₂, by rw [d2_invariant h _ _ aG aG' hE ha_G ha_G' Q Q₂ hQ hQ₂, hv]⟩

/-- **(A) Quasi-zéros pairs** : `d₂ = 1680` en `x_{2i}`, pour tout `i`. -/
theorem near_miss_even (h : Word) (hE : (m h).1 * Wm = Etw) (i : ℕ) :
    Adm h (aG ^ i * g0) (aG' ^ i * g0') ∧
      ∃ Q : LP, Mirror.DL h (aG ^ i * g0) (aG' ^ i * g0') = (U - 1) ^ 2 * Q ∧ evL Q = 1680 :=
  orbit_const h g0 g0' hE (adm0 h hE) 1680 (val0 h hE) i

/-- **(A) Quasi-zéros impairs** : `d₂ = −1680` en `x_{2i+1}`, pour tout `i`. -/
theorem near_miss_odd (h : Word) (hE : (m h).1 * Wm = Etw) (i : ℕ) :
    Adm h (aG ^ i * g1) (aG' ^ i * g1') ∧
      ∃ Q : LP, Mirror.DL h (aG ^ i * g1) (aG' ^ i * g1') = (U - 1) ^ 2 * Q ∧ evL Q = -1680 :=
  orbit_const h g1 g1' hE (adm1 h hE) (-1680) (val1 h hE) i

/-! ### Identification des points : `m(aⁱ g₀) e₁ = C gᶻ²ⁱ v₀`, `v₀ = (−107, 15)`, `C = (14, 101; 0, 1)` -/

/-- Matrice d'une fraction continue régulière `[a₀; a₁, …]` : produit des `(aᵢ, 1; 1, 0)`. -/
def cfm : List ℤ → Matrix (Fin 2) (Fin 2) ℤ
  | [] => 1
  | x :: L => !![x, 1; 1, 0] * cfm L

theorem cfm_append (L L' : List ℤ) : cfm (L ++ L') = cfm L * cfm L' := by
  induction L with
  | nil => simp [cfm]
  | cons x L ih => simp only [List.cons_append, cfm, ih, Matrix.mul_assoc]

/-- `g = M_P M_w M_P⁻¹` en coordonnées `(z, Y)`. -/
def gz : Matrix (Fin 2) (Fin 2) ℤ := !![-4060, -29369; 569, 4116]
/-- `f = C (z, Y)`, `f = (14 z + 101 Y, Y)`. -/
def Cm : Matrix (Fin 2) (Fin 2) ℤ := !![14, 101; 0, 1]

theorem cf_P : cfm [-8, 1, 6, 2] = !![-107, -50; 15, 7] := by
  simp only [cfm, Matrix.mul_one, Matrix.mul_fin_two]; norm_num
theorem cf_w : cfm [1, 1, 2, 1, 2, 2] = !![45, 19; 26, 11] := by
  simp only [cfm, Matrix.mul_one, Matrix.mul_fin_two]; norm_num
theorem gz_conj : cfm [-8, 1, 6, 2] * cfm [1, 1, 2, 1, 2, 2] = gz * cfm [-8, 1, 6, 2] := by
  rw [cf_P, cf_w]; simp only [gz, Matrix.mul_fin_two]; norm_num

/-- `gᶻʲ v₀ = M_P M_wʲ e₁` : c'est le point `x_j = [−8; 1, 6, 2, wʲ]`. -/
theorem gz_pow (j : ℕ) : (gz ^ j) *ᵥ ![-107, 15] = (cfm [-8, 1, 6, 2] * cfm [1, 1, 2, 1, 2, 2] ^ j) *ᵥ ![1, 0] := by
  have hP : cfm [-8, 1, 6, 2] *ᵥ ![1, 0] = ![-107, 15] := by
    rw [cf_P]; ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have key : ∀ j : ℕ, gz ^ j * cfm [-8, 1, 6, 2] = cfm [-8, 1, 6, 2] * cfm [1, 1, 2, 1, 2, 2] ^ j := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [pow_succ', Matrix.mul_assoc, ih, ← Matrix.mul_assoc, ← gz_conj, Matrix.mul_assoc, ← pow_succ']
  rw [← key, ← Matrix.mulVec_mulVec, hP]

theorem C_g2 : Cm * (gz * gz) = G2m * Cm := by
  simp only [Cm, gz, G2m, Matrix.mul_fin_two]; norm_num

theorem C_pow (i : ℕ) : Cm * gz ^ (2 * i) = G2m ^ i * Cm := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [show 2 * (i + 1) = 2 + 2 * i by ring, pow_add, pow_two, ← Matrix.mul_assoc, C_g2, Matrix.mul_assoc, ih,
      ← Matrix.mul_assoc, ← pow_succ']

theorem m_aGpow (i : ℕ) : (m (aG ^ i)).1 = G2m ^ i := by
  rw [map_pow, Matrix.SpecialLinearGroup.coe_pow, m_aG]

/-- Le premier mot du couple pair est bien le point `x_{2i}` : `m(aⁱ g₀) e₁ = C gᶻ²ⁱ v₀`. -/
theorem point_even (i : ℕ) : (m (aG ^ i * g0)).1 *ᵥ ![1, 0] = Cm *ᵥ ((gz ^ (2 * i)) *ᵥ ![-107, 15]) := by
  have h0 : ![(17 : ℤ), 15] = Cm *ᵥ ![-107, 15] := by
    ext i; fin_cases i <;> simp [Cm, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  rw [map_mul, Matrix.SpecialLinearGroup.coe_mul, ← Matrix.mulVec_mulVec, m_g0, m_aGpow, h0, Matrix.mulVec_mulVec,
    Matrix.mulVec_mulVec, C_pow]

/-- Le premier mot du couple impair est le point `x_{2i+1}` : `m(aⁱ g₁) e₁ = C gᶻ²ⁱ⁺¹ v₀`. -/
theorem point_odd (i : ℕ) : (m (aG ^ i * g1)).1 *ᵥ ![1, 0] = Cm *ᵥ ((gz ^ (2 * i + 1)) *ᵥ ![-107, 15]) := by
  have h0 : ![(947 : ℤ), 857] = (Cm * gz) *ᵥ ![-107, 15] := by
    ext i; fin_cases i <;> simp [Cm, gz, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply]
  rw [map_mul, Matrix.SpecialLinearGroup.coe_mul, ← Matrix.mulVec_mulVec, m_g1, m_aGpow, h0, Matrix.mulVec_mulVec,
    Matrix.mulVec_mulVec, ← Matrix.mul_assoc, ← C_pow, Matrix.mul_assoc, ← pow_succ]


/-! ## 7. (B) Les familles `[−8; 1, 3, t]` et `[−8; 1, 6, t]` : `d₂` est un polynôme cubique en `t` -/

local notation "RQ" => R3 ℚ

/-- `ℤ → ℚ` sur les coefficients. -/
noncomputable def castQ : RZ →+* RQ := R3map (Int.castRingHom ℚ)

@[simp] theorem castQ_mk (a b c : ℤ) : castQ ⟨a, b, c⟩ = ⟨(a : ℚ), (b : ℚ), (c : ℚ)⟩ := rfl
theorem castQ_c (r : RZ) : ((r.c : ℤ) : ℚ) = (castQ r).c := rfl

theorem hcast : castQ ((uR : RZˣ) : RZ) = ((uR : RQˣ) : RQ) := by
  ext <;> simp [castQ, R3map, uR_val, U3]

theorem castQ_K3 : castQ K3 = K3 := by ext <;> simp [castQ, R3map, K3, U3, U7] <;> norm_num

theorem map_Fx (p q r s v0 v1 w0 w1 : RZ) :
    castQ (Fx p q r s v0 v1 w0 w1) = Fx (castQ p) (castQ q) (castQ r) (castQ s) (castQ v0) (castQ v1) (castQ w0) (castQ w1) := by
  unfold Fx; simp only [map_sub, map_mul, map_add, map_one, castQ_K3]

/-- `ρ̄(Tⁿ)` modulo `x³`, sur `ℚ` : `uⁿ = 1 + n x + n(n − 1)/2 x²`, `[n] = n + (n³ − n)/6 x²`. -/
noncomputable def Tq (n : ℤ) : Matrix (Fin 2) (Fin 2) RQ :=
  !![⟨1, n, n * (n - 1) / 2⟩, ⟨n, 0, (n ^ 3 - n) / 6⟩; 0, ⟨1, -n, n * (n + 1) / 2⟩]

theorem repTQ : (rep (uR : RQˣ) wT).1 = !![U3, 1; 0, U7] := by rw [rep_T]; rfl

theorem rep_Tq (n : ℤ) : (rep (uR : RQˣ) (wT ^ n)).1 = Tq n := by
  induction n using Int.induction_on with
  | zero =>
    rw [zpow_zero, map_one]
    ext i j : 1; fin_cases i <;> fin_cases j <;> ext <;> simp [Tq]
  | succ n ih =>
    rw [zpow_add_one, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih, repTQ]
    ext i j : 1; fin_cases i <;> fin_cases j <;> ext <;>
      simp [Tq, U3, U7, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
  | pred n ih =>
    rw [zpow_sub_one, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih, map_inv, Matrix.SpecialLinearGroup.coe_inv,
      repTQ]
    ext i j : 1; fin_cases i <;> fin_cases j <;> ext <;>
      simp [Tq, U3, U7, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two] <;> ring

theorem repQ_wordOf (L : List (Bool × Bool)) (i j : Fin 2) :
    (rep (uR : RQˣ) (L7.wordOf L)).1 i j = castQ (toM (ev3 L) i j) := by
  rw [← Golden.map_rep uR castQ uR hcast, rep_wordOf3]

/-- Les mots de la famille : `g(k) = w_M · T^{s k} · w_N`. -/
noncomputable def gB (LM LN : List (Bool × Bool)) (s k : ℤ) : Word := L7.wordOf LM * wT ^ (s * k) * L7.wordOf LN

theorem repQ_gB (LM LN : List (Bool × Bool)) (s k : ℤ) :
    (rep (uR : RQˣ) (gB LM LN s k)).1 = (rep uR (L7.wordOf LM)).1 * Tq (s * k) * (rep uR (L7.wordOf LN)).1 := by
  rw [gB, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, rep_Tq]

/-- `d₂` via `ℚ`. -/
theorem famQ (h g g' : Word) (hE : (m h).1 * Wm = Etw) :
    ((piZ (Mirror.DL h g g')).c : ℚ) = (Fx ⟨-232, -784, -10508⟩ ⟨-575, -286, -24479⟩ ⟨-209, -286, -8019⟩ ⟨-518, 784, -21467⟩
      ((rep (uR : RQˣ) g).1 0 0) ((rep uR g).1 1 0) ((rep uR g').1 0 0) ((rep uR g').1 1 0)).c := by
  rw [piZ_DLh h g g' hE, castQ_c, map_Fx, Golden.map_rep uR castQ uR hcast, Golden.map_rep uR castQ uR hcast,
    Golden.map_rep uR castQ uR hcast, Golden.map_rep uR castQ uR hcast]
  simp only [castQ_mk]; push_cast; rfl

/-- `m(Tⁿ) = (1, n; 0, 1)`. -/
theorem m_Tn (n : ℤ) : (m (wT ^ n)).1 = !![1, n; 0, 1] := by
  induction n using Int.induction_on with
  | zero => rw [zpow_zero, map_one]; ext i j : 1; fin_cases i <;> fin_cases j <;> rfl
  | succ n ih =>
    rw [zpow_add_one, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih, m_T]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [matT, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
  | pred n ih =>
    rw [zpow_sub_one, map_mul, Matrix.SpecialLinearGroup.coe_mul, ih, map_inv, Matrix.SpecialLinearGroup.coe_inv, m_T]
    ext i j : 1; fin_cases i <;> fin_cases j <;> simp [matT, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]
      <;> ring

theorem m_gB (LM LN : List (Bool × Bool)) (s k : ℤ) :
    (m (gB LM LN s k)).1 = L7.toMZ (L7.evZ LM) * !![1, s * k; 0, 1] * L7.toMZ (L7.evZ LN) := by
  rw [gB, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, m_Tn,
    L7.m_wordOf, L7.m_wordOf]

/-- Les polynômes de GAP (`gap14_proofs.txt`). -/
def p13 (c0 t : ℤ) : ℤ := 10 * t ^ 3 - 750 * t ^ 2 + 5780 * t + c0
def p16 (t : ℤ) : ℤ := 1590 * t ^ 3 - 6510 * t ^ 2 + 4140 * t + 6720

theorem cf13 (t : ℤ) : cfm [-8, 1, 3, t] *ᵥ ![1, 0] = ![-29 * t - 7, 4 * t + 1] := by
  ext i; fin_cases i <;> simp [cfm, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring
theorem cf16 (t : ℤ) : cfm [-8, 1, 6, t] *ᵥ ![1, 0] = ![-50 * t - 7, 7 * t + 1] := by
  ext i; fin_cases i <;> simp [cfm, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

/-! ### Famille `[-8, 1, 3, t]`, `t = 4 + 14 k` -/

/-- Le point : `m(g(k)) e₁ = C (z, Y)`, avec `z/Y = [-8, 1, 3, t]`, `t = 4 + 14k` (cf. `cf13`). -/
theorem point_13a (k : ℤ) : (m (gB L_M13 L_N13a (-4) k)).1 *ᵥ ![1, 0] = Cm *ᵥ ![-29 * (4 + 14 * k) - 7, 4 * (4 + 14 * k) + 1] := by
  rw [m_gB, evZ_M13, evZ_N13a]
  ext i; fin_cases i <;> simp [Cm, L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem adm_13a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M13 L_N13a (-4) k) (gB L_M13p L_N13pa (-1) k) := by
  unfold Adm; rw [hE, m_gB, m_gB, evZ_M13, evZ_N13a, evZ_M13p, evZ_N13pa]
  ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem val_13a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) (Q : LP)
    (hQ : Mirror.DL h (gB L_M13 L_N13a (-4) k) (gB L_M13p L_N13pa (-1) k) = (U - 1) ^ 2 * Q) :
    evL Q = p13 (-13440) (4 + 14 * k) := by
  apply Int.cast_injective (α := ℚ)
  rw [← piZ_sq Q, ← hQ, famQ h _ _ hE, repQ_gB, repQ_gB]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, repQ_wordOf, ev3_M13, ev3_N13a, ev3_M13p, ev3_N13pa, toM, Tq,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, castQ_mk, map_zero]
  simp only [Fx, K3, U3, U7, mul_a, mul_b, mul_c, add_a, add_b, add_c, sub_a, sub_b, sub_c, one_a, one_b, one_c,
    zero_a, zero_b, zero_c, p13, p16]
  push_cast; ring

theorem bound_13a (k : ℤ) (hk : k ≠ 0) : 15120 ≤ |p13 (-13440) (4 + 14 * k)| := by
  rcases le_or_gt 5 k with h5 | h5
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = 5 + j := ⟨(k - 5).toNat, by omega⟩
    apply le_abs.mpr; left
    have e : p13 (-13440) (4 + 14 * (5 + (j : ℤ))) = 27440 * (j : ℤ) ^ 3 + 288120 * (j : ℤ) ^ 2 + 826840 * (j : ℤ) + 359520 := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 27440 * (j : ℤ) ^ 3 + 288120 * (j : ℤ) ^ 2 + 826840 * (j : ℤ) := by positivity
    rw [e]; linarith
  rcases le_or_gt k (-1) with h1 | h1
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = -1 - j := ⟨(-1 - k).toNat, by omega⟩
    apply le_abs.mpr; right
    have e : p13 (-13440) (4 + 14 * (-1 - (j : ℤ))) = -(27440 * (j : ℤ) ^ 3 + 205800 * (j : ℤ) ^ 2 + 332920 * (j : ℤ) + 156240) := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 27440 * (j : ℤ) ^ 3 + 205800 * (j : ℤ) ^ 2 + 332920 * (j : ℤ) := by positivity
    rw [e]; linarith
  interval_cases k <;> first | exact absurd rfl hk | norm_num [p13, p16]

/-! ### Famille `[-8, 1, 3, t]`, `t = 8 + 14 k` -/

/-- Le point : `m(g(k)) e₁ = C (z, Y)`, avec `z/Y = [-8, 1, 3, t]`, `t = 8 + 14k` (cf. `cf13`). -/
theorem point_13b (k : ℤ) : (m (gB L_M13 L_N13b (-4) k)).1 *ᵥ ![1, 0] = Cm *ᵥ ![-29 * (8 + 14 * k) - 7, 4 * (8 + 14 * k) + 1] := by
  rw [m_gB, evZ_M13, evZ_N13b]
  ext i; fin_cases i <;> simp [Cm, L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem adm_13b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M13 L_N13b (-4) k) (gB L_M13p L_N13pb (-1) k) := by
  unfold Adm; rw [hE, m_gB, m_gB, evZ_M13, evZ_N13b, evZ_M13p, evZ_N13pb]
  ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem val_13b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) (Q : LP)
    (hQ : Mirror.DL h (gB L_M13 L_N13b (-4) k) (gB L_M13p L_N13pb (-1) k) = (U - 1) ^ 2 * Q) :
    evL Q = p13 20160 (8 + 14 * k) := by
  apply Int.cast_injective (α := ℚ)
  rw [← piZ_sq Q, ← hQ, famQ h _ _ hE, repQ_gB, repQ_gB]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, repQ_wordOf, ev3_M13, ev3_N13b, ev3_M13p, ev3_N13pb, toM, Tq,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, castQ_mk, map_zero]
  simp only [Fx, K3, U3, U7, mul_a, mul_b, mul_c, add_a, add_b, add_c, sub_a, sub_b, sub_c, one_a, one_b, one_c,
    zero_a, zero_b, zero_c, p13, p16]
  push_cast; ring

theorem bound_13b (k : ℤ) (hk : k ≠ 0) : 15120 ≤ |p13 20160 (8 + 14 * k)| := by
  rcases le_or_gt 5 k with h5 | h5
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = 5 + j := ⟨(k - 5).toNat, by omega⟩
    apply le_abs.mpr; left
    have e : p13 20160 (8 + 14 * (5 + (j : ℤ))) = 27440 * (j : ℤ) ^ 3 + 311640 * (j : ℤ) ^ 2 + 998200 * (j : ℤ) + 653520 := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 27440 * (j : ℤ) ^ 3 + 311640 * (j : ℤ) ^ 2 + 998200 * (j : ℤ) := by positivity
    rw [e]; linarith
  rcases le_or_gt k (-1) with h1 | h1
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = -1 - j := ⟨(-1 - k).toNat, by omega⟩
    apply le_abs.mpr; right
    have e : p13 20160 (8 + 14 * (-1 - (j : ℤ))) = -(27440 * (j : ℤ) ^ 3 + 182280 * (j : ℤ) ^ 2 + 222040 * (j : ℤ) + 43680) := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 27440 * (j : ℤ) ^ 3 + 182280 * (j : ℤ) ^ 2 + 222040 * (j : ℤ) := by positivity
    rw [e]; linarith
  interval_cases k <;> first | exact absurd rfl hk | norm_num [p13, p16]

/-! ### Famille `[-8, 1, 6, t]`, `t = 2 + 14 k` -/

/-- Le point : `m(g(k)) e₁ = C (z, Y)`, avec `z/Y = [-8, 1, 6, t]`, `t = 2 + 14k` (cf. `cf16`). -/
theorem point_16a (k : ℤ) : (m (gB L_M16 L_N16a (-49) k)).1 *ᵥ ![1, 0] = Cm *ᵥ ![-50 * (2 + 14 * k) - 7, 7 * (2 + 14 * k) + 1] := by
  rw [m_gB, evZ_M16, evZ_N16a]
  ext i; fin_cases i <;> simp [Cm, L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem adm_16a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M16 L_N16a (-49) k) (gB L_M16p L_N16pa (-4) k) := by
  unfold Adm; rw [hE, m_gB, m_gB, evZ_M16, evZ_N16a, evZ_M16p, evZ_N16pa]
  ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem val_16a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) (Q : LP)
    (hQ : Mirror.DL h (gB L_M16 L_N16a (-49) k) (gB L_M16p L_N16pa (-4) k) = (U - 1) ^ 2 * Q) :
    evL Q = p16 (2 + 14 * k) := by
  apply Int.cast_injective (α := ℚ)
  rw [← piZ_sq Q, ← hQ, famQ h _ _ hE, repQ_gB, repQ_gB]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, repQ_wordOf, ev3_M16, ev3_N16a, ev3_M16p, ev3_N16pa, toM, Tq,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, castQ_mk, map_zero]
  simp only [Fx, K3, U3, U7, mul_a, mul_b, mul_c, add_a, add_b, add_c, sub_a, sub_b, sub_c, one_a, one_b, one_c,
    zero_a, zero_b, zero_c, p13, p16]
  push_cast; ring

theorem bound_16a (k : ℤ) (hk : k ≠ 0) : 15120 ≤ |p16 (2 + 14 * k)| := by
  rcases le_or_gt 1 k with h5 | h5
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = 1 + j := ⟨(k - 1).toNat, by omega⟩
    apply le_abs.mpr; left
    have e : p16 (2 + 14 * (1 + (j : ℤ))) = 4362960 * (j : ℤ) ^ 3 + 13682760 * (j : ℤ) ^ 2 + 14237160 * (j : ℤ) + 4919040 := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 4362960 * (j : ℤ) ^ 3 + 13682760 * (j : ℤ) ^ 2 + 14237160 * (j : ℤ) := by positivity
    rw [e]; linarith
  rcases le_or_gt k (-1) with h1 | h1
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = -1 - j := ⟨(-1 - k).toNat, by omega⟩
    apply le_abs.mpr; right
    have e : p16 (2 + 14 * (-1 - (j : ℤ))) = -(4362960 * (j : ℤ) ^ 3 + 12495000 * (j : ℤ) ^ 2 + 11861640 * (j : ℤ) + 3727920) := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 4362960 * (j : ℤ) ^ 3 + 12495000 * (j : ℤ) ^ 2 + 11861640 * (j : ℤ) := by positivity
    rw [e]; linarith
  interval_cases k <;> first | exact absurd rfl hk | norm_num [p13, p16]

/-! ### Famille `[-8, 1, 6, t]`, `t = 12 + 14 k` -/

/-- Le point : `m(g(k)) e₁ = C (z, Y)`, avec `z/Y = [-8, 1, 6, t]`, `t = 12 + 14k` (cf. `cf16`). -/
theorem point_16b (k : ℤ) : (m (gB L_M16 L_N16b (-49) k)).1 *ᵥ ![1, 0] = Cm *ᵥ ![-50 * (12 + 14 * k) - 7, 7 * (12 + 14 * k) + 1] := by
  rw [m_gB, evZ_M16, evZ_N16b]
  ext i; fin_cases i <;> simp [Cm, L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem adm_16b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M16 L_N16b (-49) k) (gB L_M16p L_N16pb (-4) k) := by
  unfold Adm; rw [hE, m_gB, m_gB, evZ_M16, evZ_N16b, evZ_M16p, evZ_N16pb]
  ext i; fin_cases i <;> simp [L7.toMZ, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.mul_apply] <;> ring

theorem val_16b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) (Q : LP)
    (hQ : Mirror.DL h (gB L_M16 L_N16b (-49) k) (gB L_M16p L_N16pb (-4) k) = (U - 1) ^ 2 * Q) :
    evL Q = p16 (12 + 14 * k) := by
  apply Int.cast_injective (α := ℚ)
  rw [← piZ_sq Q, ← hQ, famQ h _ _ hE, repQ_gB, repQ_gB]
  simp only [Matrix.mul_apply, Fin.sum_univ_two, repQ_wordOf, ev3_M16, ev3_N16b, ev3_M16p, ev3_N16pb, toM, Tq,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.head_cons, castQ_mk, map_zero]
  simp only [Fx, K3, U3, U7, mul_a, mul_b, mul_c, add_a, add_b, add_c, sub_a, sub_b, sub_c, one_a, one_b, one_c,
    zero_a, zero_b, zero_c, p13, p16]
  push_cast; ring

theorem bound_16b (k : ℤ) (hk : k ≠ 0) : 15120 ≤ |p16 (12 + 14 * k)| := by
  rcases le_or_gt 1 k with h5 | h5
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = 1 + j := ⟨(k - 1).toNat, by omega⟩
    apply le_abs.mpr; left
    have e : p16 (12 + 14 * (1 + (j : ℤ))) = 4362960 * (j : ℤ) ^ 3 + 23031960 * (j : ℤ) ^ 2 + 40461960 * (j : ℤ) + 23659440 := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 4362960 * (j : ℤ) ^ 3 + 23031960 * (j : ℤ) ^ 2 + 40461960 * (j : ℤ) := by positivity
    rw [e]; linarith
  rcases le_or_gt k (-1) with h1 | h1
  · obtain ⟨j, rfl⟩ : ∃ j : ℕ, k = -1 - j := ⟨(-1 - k).toNat, by omega⟩
    apply le_abs.mpr; right
    have e : p16 (12 + 14 * (-1 - (j : ℤ))) = -(4362960 * (j : ℤ) ^ 3 + 3145800 * (j : ℤ) ^ 2 + 689640 * (j : ℤ) + 40320) := by
      simp only [p13, p16]; ring
    have : (0 : ℤ) ≤ 4362960 * (j : ℤ) ^ 3 + 3145800 * (j : ℤ) ^ 2 + 689640 * (j : ℤ) := by positivity
    rw [e]; linarith
  interval_cases k <;> first | exact absurd rfl hk | norm_num [p13, p16]


/-! ### Bilan des quatre familles -/

theorem gap_of (x : ℤ) (hx : x = 1680 ∨ x = -1680 ∨ 15120 ≤ |x|) :
    1680 ≤ |x| ∧ ∀ j : ℤ, 2 ≤ j → j ≤ 8 → |x| ≠ 1680 * j := by
  rcases hx with rfl | rfl | hx
  · refine ⟨by norm_num, fun j h2 h8 => ?_⟩; norm_num; omega
  · refine ⟨by norm_num, fun j h2 h8 => ?_⟩; norm_num; omega
  · exact ⟨by linarith, fun j h2 h8 e => by rw [e] at hx; linarith⟩

/-- **(B) Famille `[-8; 1, 3, t]`, `t ≡ 4 (mod 14)`.** Pour tout `k : ℤ`, avec `t = 4 + 14 k` : le couple
`(g(k), g′(k))` est admissible, `D = (u − 1)² Q`, `d₂ = Q(1) = p13 (-13440) t`, et `|d₂| ≥ 1680`,
`|d₂| ∉ {2, …, 8} · 1680`. -/
theorem family_13a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M13 L_N13a (-4) k) (gB L_M13p L_N13pa (-1) k) ∧
    ∃ Q : LP, Mirror.DL h (gB L_M13 L_N13a (-4) k) (gB L_M13p L_N13pa (-1) k) = (U - 1) ^ 2 * Q ∧
      evL Q = p13 (-13440) (4 + 14 * k) ∧ 1680 ≤ |evL Q| ∧ ∀ j : ℤ, 2 ≤ j → j ≤ 8 → |evL Q| ≠ 1680 * j := by
  have hadm := adm_13a h hE k
  obtain ⟨Q, hQ⟩ := DoubleZero.DL_double h _ _ 28 (by norm_num) (htr h hE) hadm
  have hv := val_13a h hE k Q hQ
  refine ⟨hadm, Q, hQ, hv, gap_of _ ?_⟩
  rw [hv]
  by_cases hk : k = 0
  · subst hk; norm_num [p13, p16]
  · exact Or.inr (Or.inr (bound_13a k hk))

/-- **(B) Famille `[-8; 1, 3, t]`, `t ≡ 8 (mod 14)`.** Pour tout `k : ℤ`, avec `t = 8 + 14 k` : le couple
`(g(k), g′(k))` est admissible, `D = (u − 1)² Q`, `d₂ = Q(1) = p13 20160 t`, et `|d₂| ≥ 1680`,
`|d₂| ∉ {2, …, 8} · 1680`. -/
theorem family_13b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M13 L_N13b (-4) k) (gB L_M13p L_N13pb (-1) k) ∧
    ∃ Q : LP, Mirror.DL h (gB L_M13 L_N13b (-4) k) (gB L_M13p L_N13pb (-1) k) = (U - 1) ^ 2 * Q ∧
      evL Q = p13 20160 (8 + 14 * k) ∧ 1680 ≤ |evL Q| ∧ ∀ j : ℤ, 2 ≤ j → j ≤ 8 → |evL Q| ≠ 1680 * j := by
  have hadm := adm_13b h hE k
  obtain ⟨Q, hQ⟩ := DoubleZero.DL_double h _ _ 28 (by norm_num) (htr h hE) hadm
  have hv := val_13b h hE k Q hQ
  refine ⟨hadm, Q, hQ, hv, gap_of _ ?_⟩
  rw [hv]
  by_cases hk : k = 0
  · subst hk; norm_num [p13, p16]
  · exact Or.inr (Or.inr (bound_13b k hk))

/-- **(B) Famille `[-8; 1, 6, t]`, `t ≡ 2 (mod 14)`.** Pour tout `k : ℤ`, avec `t = 2 + 14 k` : le couple
`(g(k), g′(k))` est admissible, `D = (u − 1)² Q`, `d₂ = Q(1) = p16 t`, et `|d₂| ≥ 1680`,
`|d₂| ∉ {2, …, 8} · 1680`. -/
theorem family_16a (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M16 L_N16a (-49) k) (gB L_M16p L_N16pa (-4) k) ∧
    ∃ Q : LP, Mirror.DL h (gB L_M16 L_N16a (-49) k) (gB L_M16p L_N16pa (-4) k) = (U - 1) ^ 2 * Q ∧
      evL Q = p16 (2 + 14 * k) ∧ 1680 ≤ |evL Q| ∧ ∀ j : ℤ, 2 ≤ j → j ≤ 8 → |evL Q| ≠ 1680 * j := by
  have hadm := adm_16a h hE k
  obtain ⟨Q, hQ⟩ := DoubleZero.DL_double h _ _ 28 (by norm_num) (htr h hE) hadm
  have hv := val_16a h hE k Q hQ
  refine ⟨hadm, Q, hQ, hv, gap_of _ ?_⟩
  rw [hv]
  by_cases hk : k = 0
  · subst hk; norm_num [p13, p16]
  · exact Or.inr (Or.inr (bound_16a k hk))

/-- **(B) Famille `[-8; 1, 6, t]`, `t ≡ 12 (mod 14)`.** Pour tout `k : ℤ`, avec `t = 12 + 14 k` : le couple
`(g(k), g′(k))` est admissible, `D = (u − 1)² Q`, `d₂ = Q(1) = p16 t`, et `|d₂| ≥ 1680`,
`|d₂| ∉ {2, …, 8} · 1680`. -/
theorem family_16b (h : Word) (hE : (m h).1 * Wm = Etw) (k : ℤ) :
    Adm h (gB L_M16 L_N16b (-49) k) (gB L_M16p L_N16pb (-4) k) ∧
    ∃ Q : LP, Mirror.DL h (gB L_M16 L_N16b (-49) k) (gB L_M16p L_N16pb (-4) k) = (U - 1) ^ 2 * Q ∧
      evL Q = p16 (12 + 14 * k) ∧ 1680 ≤ |evL Q| ∧ ∀ j : ℤ, 2 ≤ j → j ≤ 8 → |evL Q| ≠ 1680 * j := by
  have hadm := adm_16b h hE k
  obtain ⟨Q, hQ⟩ := DoubleZero.DL_double h _ _ 28 (by norm_num) (htr h hE) hadm
  have hv := val_16b h hE k Q hQ
  refine ⟨hadm, Q, hQ, hv, gap_of _ ?_⟩
  rw [hv]
  by_cases hk : k = 0
  · subst hk; norm_num [p13, p16]
  · exact Or.inr (Or.inr (bound_16b k hk))

end GapFam
end Obstruction

#print axioms Obstruction.GapFam.d2_invariant
#print axioms Obstruction.GapFam.near_miss_even
#print axioms Obstruction.GapFam.near_miss_odd
#print axioms Obstruction.GapFam.point_even
#print axioms Obstruction.GapFam.point_odd
#print axioms Obstruction.GapFam.gz_pow
#print axioms Obstruction.GapFam.val_13a
#print axioms Obstruction.GapFam.val_13b
#print axioms Obstruction.GapFam.val_16a
#print axioms Obstruction.GapFam.val_16b
#print axioms Obstruction.GapFam.family_13a
#print axioms Obstruction.GapFam.family_13b
#print axioms Obstruction.GapFam.family_16a
#print axioms Obstruction.GapFam.family_16b
