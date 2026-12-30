import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.Matrix.Trace

/-!
# Piste PU : neutralité des blocs — partie algébrique de la pompe bilatérale

Pompe bilatérale : γ ↦ G₁ γ G₂ avec G₁ U G₂ = U, où U = (m r ; 0 m).
On montre (pour tout j) : γ_j + U = G₁^j (γ + U) G₂^j, et si X γ = γ + U alors
X_j := G₁^j X G₁⁻ʲ vérifie X_j γ_j = γ_j + U  (donc (n_j, Y_j) admissible, X_j conjugué à X).
Puis les identités concrètes de la famille de niveau 34 des jumelles (m = 28, r = 10).
-/

set_option linter.unusedSimpArgs false
namespace PU

section Monoid
variable {M : Type*} [Monoid M]

theorem pump_fix (G1 G2 U : M) (h : G1 * U * G2 = U) :
    ∀ j : ℕ, G1 ^ j * U * G2 ^ j = U := by
  intro j
  induction j with
  | zero => simp
  | succ k ih =>
    calc G1 ^ (k + 1) * U * G2 ^ (k + 1) = G1 ^ k * (G1 * U * G2) * G2 ^ k := by
          rw [pow_succ, pow_succ']; simp only [mul_assoc]
      _ = U := by rw [h, ih]

theorem inv_pow_mul (A Ai : M) (h : Ai * A = 1) : ∀ j : ℕ, Ai ^ j * A ^ j = 1 := by
  intro j
  induction j with
  | zero => simp
  | succ k ih =>
    calc Ai ^ (k + 1) * A ^ (k + 1) = Ai ^ k * (Ai * A) * A ^ k := by
          rw [pow_succ, pow_succ']; simp only [mul_assoc]
      _ = 1 := by rw [h, mul_one, ih]

/-- intertwining : G1 * P = P * V  ⇒  G1^j * P = P * V^j -/
theorem intertwine (G1 P V : M) (h : G1 * P = P * V) : ∀ j : ℕ, G1 ^ j * P = P * V ^ j := by
  intro j
  induction j with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, mul_assoc, h, ← mul_assoc, ih, mul_assoc, ← pow_succ]

end Monoid

section Ring
variable {R : Type*} [Ring R]

/-- la matrice « a » suit la pompe : γ_j + U = G1^j (γ+U) G2^j -/
theorem pump_shift (G1 G2 U γ : R) (h : G1 * U * G2 = U) (j : ℕ) :
    G1 ^ j * γ * G2 ^ j + U = G1 ^ j * (γ + U) * G2 ^ j := by
  rw [mul_add, add_mul, pump_fix G1 G2 U h j]

/-- admissibilité propagée : X γ = γ + U ⇒ (G1^j X G1inv^j)(G1^j γ G2^j) = G1^j γ G2^j + U -/
theorem pump_admissible (G1 G1i G2 U γ X : R) (h : G1 * U * G2 = U) (hi : G1i * G1 = 1)
    (hX : X * γ = γ + U) (j : ℕ) :
    (G1 ^ j * X * G1i ^ j) * (G1 ^ j * γ * G2 ^ j) = G1 ^ j * γ * G2 ^ j + U := by
  have e1 : (G1 ^ j * X * G1i ^ j) * (G1 ^ j * γ * G2 ^ j)
      = G1 ^ j * X * (G1i ^ j * G1 ^ j) * γ * G2 ^ j := by simp only [mul_assoc]
  rw [e1, inv_pow_mul G1 G1i hi j, mul_one, mul_assoc (G1 ^ j) X γ, hX, pump_shift G1 G2 U γ h j]

end Ring

/-! ## Famille de niveau 34 des jumelles : mot H·B^j·C·B^j·T -/

open Matrix

def Mq (a : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![a, 1; 1, 0]
def Mw : List ℤ → Matrix (Fin 2) (Fin 2) ℤ
  | [] => 1
  | a :: w => Mq a * Mw w

def MH : Matrix (Fin 2) (Fin 2) ℤ := Mw [0,1,2,2,1,1,1]
def MB : Matrix (Fin 2) (Fin 2) ℤ := Mw [10,1,1,1]
def MC : Matrix (Fin 2) (Fin 2) ℤ := Mw [10,1,4]
def MT : Matrix (Fin 2) (Fin 2) ℤ := Mw [7,1,2]
def Dm : Matrix (Fin 2) (Fin 2) ℤ := !![1, 0; 0, -1]
def G1 : Matrix (Fin 2) (Fin 2) ℤ := !![473, -309; 672, -439]
def G1i : Matrix (Fin 2) (Fin 2) ℤ := !![-439, 309; -672, 473]
def G2 : Matrix (Fin 2) (Fin 2) ℤ := !![-199, 69; -672, 233]
def U : Matrix (Fin 2) (Fin 2) ℤ := !![28, 10; 0, 28]
def γ0 : Matrix (Fin 2) (Fin 2) ℤ := !![25641, -8909; 36431, -12658]
def X0 : Matrix (Fin 2) (Fin 2) ℤ := !![-718733, 505862; -1020068, 717949]

theorem MH_val : MH = !![19, 12; 27, 17] := by
  simp [MH, Mw, Mq, Matrix.mul_fin_two]
theorem MB_val : MB = !![32, 21; 3, 2] := by
  simp [MB, Mw, Mq, Matrix.mul_fin_two]
theorem MC_val : MC = !![54, 11; 5, 1] := by
  simp [MC, Mw, Mq, Matrix.mul_fin_two]
theorem MT_val : MT = !![23, 8; 3, 1] := by
  simp [MT, Mw, Mq, Matrix.mul_fin_two]

theorem G1_inv : G1i * G1 = 1 := by
  simp [G1i, G1, Matrix.mul_fin_two, Matrix.one_fin_two]
theorem G1_MH : G1 * MH = MH * MB := by
  rw [MH_val, MB_val]; simp [G1, Matrix.mul_fin_two]
theorem G2_MT : (MT * Dm) * G2 = MB * (MT * Dm) := by
  rw [MT_val, MB_val]; simp [Dm, G2, Matrix.mul_fin_two]
theorem G2_MT' : (MT * Dm) * G2 = MB * (MT * Dm) := G2_MT
theorem pump_U : G1 * U * G2 = U := by
  simp [G1, U, G2, Matrix.mul_fin_two]
theorem gamma0_word : MH * MC * MT * Dm = γ0 := by
  rw [MH_val, MC_val, MT_val]; simp [Dm, γ0, Matrix.mul_fin_two]
theorem X0_adm : X0 * γ0 = γ0 + U := by
  simp [X0, γ0, U, Matrix.mul_fin_two]
theorem X0_tr : X0 0 0 + X0 1 1 = -784 := by simp [X0]
theorem X0_det : X0.det = -1 := by simp [X0, Matrix.det_fin_two]

/-- pour tout j, la matrice du mot H·B^j·C·B^j·T (corrigée par Dm) vaut G1^j γ0 G2^j -/
theorem word_eq (j : ℕ) : MH * MB ^ j * MC * MB ^ j * MT * Dm = G1 ^ j * γ0 * G2 ^ j := by
  have h1 : G1 ^ j * MH = MH * MB ^ j := intertwine G1 MH MB G1_MH j
  have h2 : (MT * Dm) * G2 ^ j = MB ^ j * (MT * Dm) := (intertwine MB (MT * Dm) G2 G2_MT.symm j).symm
  calc MH * MB ^ j * MC * MB ^ j * MT * Dm = (MH * MB ^ j) * MC * (MB ^ j * (MT * Dm)) := by
        simp only [mul_assoc]
    _ = (G1 ^ j * MH) * MC * ((MT * Dm) * G2 ^ j) := by rw [h1, h2]
    _ = G1 ^ j * (MH * MC * MT * Dm) * G2 ^ j := by simp only [mul_assoc]
    _ = G1 ^ j * γ0 * G2 ^ j := by rw [gamma0_word]

/-- **Théorème (famille 34, tout j)** : avec γ_j la matrice du mot H·B^j·C·B^j·T et
X_j := G1^j X0 G1⁻ʲ, on a X_j γ_j = γ_j + U ; X_j a trace −784 et dét −1 (conjugué de X0). -/
theorem family34_admissible (j : ℕ) :
    (G1 ^ j * X0 * G1i ^ j) * (MH * MB ^ j * MC * MB ^ j * MT * Dm)
      = (MH * MB ^ j * MC * MB ^ j * MT * Dm) + U := by
  rw [word_eq]; exact pump_admissible G1 G1i G2 U γ0 X0 pump_U G1_inv X0_adm j

theorem G1_det : G1.det = 1 := by simp [G1, Matrix.det_fin_two]
theorem G1i_det : G1i.det = 1 := by simp [G1i, Matrix.det_fin_two]

theorem family34_det (j : ℕ) : (G1 ^ j * X0 * G1i ^ j).det = -1 := by
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_pow, Matrix.det_pow, G1_det, G1i_det, X0_det]
  simp

theorem family34_trace (j : ℕ) : Matrix.trace (G1 ^ j * X0 * G1i ^ j) = -784 := by
  have hc : G1i ^ j * G1 ^ j = 1 := inv_pow_mul G1 G1i G1_inv j
  rw [Matrix.trace_mul_comm, ← mul_assoc, hc, one_mul, Matrix.trace_fin_two]
  exact X0_tr

end PU

#print axioms PU.family34_admissible
#print axioms PU.family34_det
#print axioms PU.family34_trace
#print axioms PU.pump_admissible
