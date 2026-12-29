/-
Le pont avec les rationnels quantiques de Morier-Genoud–Ovsienko (MGO).

Posons `q = u²`. MGO déforment l'action de `PSL₂(ℤ)` sur `ℚ ∪ {∞}` par les matrices
`T_q = (q, 1 ; 0, 1)` et `S_q = (0, -1 ; q, 0)`, agissant sur les couples (numérateur, dénominateur) :
`T_q (X, Y) = (qX + Y, Y)` donne `[x + 1]_q = q [x]_q + 1`, et `S_q (X, Y) = (-Y, qX)` donne
`[-1/x]_q = -1/(q [x]_q)`. Le rationnel quantique de la fraction `g · ∞` est donc le quotient
numérateur/dénominateur de `M_q(g) e₁`.

`Cq = diag(1, u)`, `lamQ g = u^{(somme des exposants de g)}`, `Mq` le morphisme `S ↦ S_q`, `T ↦ T_q`.

* `conj_rep` : **`lamQ g • (Cq ρ_u(g)) = M_q(g) Cq`** pour tout mot `g` (égalité exacte de matrices) ;
* `vec_rep` : **`lamQ g • (v₀, u v₁) = M_q(g) e₁`**, où `v = ρ_u(g) e₁`.

Autrement dit le vecteur quantique `(v₀, u v₁)` est, à un scalaire inversible près, le couple
(numérateur, dénominateur) MGO de `g · ∞` : `[g · ∞]_q = v₀ / (u v₁)`.
-/
import Mirror
namespace Obstruction
namespace QRational
open Matrix Golden

section Field
variable {K : Type*} [Field K] (u : Kˣ)

/-- `T_q = (q, 1 ; 0, 1)` avec `q = u²`. -/
def Tq : Matrix (Fin 2) (Fin 2) K := !![(u : K) ^ 2, 1; 0, 1]
/-- `S_q = (0, -1 ; q, 0)` avec `q = u²`. -/
def Sq : Matrix (Fin 2) (Fin 2) K := !![0, -1; (u : K) ^ 2, 0]

/-- `T_q` comme unité. -/
noncomputable def TqU : (Matrix (Fin 2) (Fin 2) K)ˣ where
  val := Tq u
  inv := !![((u : K) ^ 2)⁻¹, -((u : K) ^ 2)⁻¹; 0, 1]
  val_inv := by
    have hu : (u : K) ≠ 0 := u.ne_zero
    ext i j; fin_cases i <;> fin_cases j <;> simp [Tq, Matrix.mul_apply, Fin.sum_univ_two, hu]
  inv_val := by
    have hu : (u : K) ≠ 0 := u.ne_zero
    ext i j; fin_cases i <;> fin_cases j <;> simp [Tq, Matrix.mul_apply, Fin.sum_univ_two, hu]

/-- `S_q` comme unité. -/
noncomputable def SqU : (Matrix (Fin 2) (Fin 2) K)ˣ where
  val := Sq u
  inv := !![0, ((u : K) ^ 2)⁻¹; -1, 0]
  val_inv := by
    have hu : (u : K) ≠ 0 := u.ne_zero
    ext i j; fin_cases i <;> fin_cases j <;> simp [Sq, Matrix.mul_apply, Fin.sum_univ_two, hu]
  inv_val := by
    have hu : (u : K) ≠ 0 := u.ne_zero
    ext i j; fin_cases i <;> fin_cases j <;> simp [Sq, Matrix.mul_apply, Fin.sum_univ_two, hu]

/-- Le morphisme MGO : `S ↦ S_q`, `T ↦ T_q`. -/
noncomputable def Mq : Word →* (Matrix (Fin 2) (Fin 2) K)ˣ :=
  FreeGroup.lift (fun b => if b then TqU u else SqU u)

/-- Le facteur scalaire : `u` à la puissance la somme des exposants. -/
def lamQ : Word →* Kˣ := FreeGroup.lift (fun _ => u)

/-- La conjugante diagonale `diag(1, u)`. -/
def Cq : Matrix (Fin 2) (Fin 2) K := !![1, 0; 0, (u : K)]

/-- MGO, translation : `T_q (X, Y) = (qX + Y, Y)`, i.e. `[x+1]_q = q[x]_q + 1`. -/
theorem Tq_act (X Y : K) : Tq u *ᵥ ![X, Y] = ![(u : K) ^ 2 * X + Y, Y] := by
  ext i; fin_cases i <;> simp [Tq, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- MGO, inversion : `S_q (X, Y) = (-Y, qX)`, i.e. `[-1/x]_q = -1/(q[x]_q)`. -/
theorem Sq_act (X Y : K) : Sq u *ᵥ ![X, Y] = ![-Y, (u : K) ^ 2 * X] := by
  ext i; fin_cases i <;> simp [Sq, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- **Conjugaison** : `lamQ g • (Cq ρ_u(g)) = M_q(g) Cq` pour tout mot `g`. -/
theorem conj_rep (w : Word) :
    ((lamQ u w : Kˣ) : K) • (Cq u * (rep u w).1) = ((Mq u w : (Matrix (Fin 2) (Fin 2) K)ˣ) : Matrix _ _ K) * Cq u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  induction w using FreeGroup.induction_on with
  | one => simp [lamQ, Mq]
  | of b =>
    cases b
    · simp only [lamQ, Mq, FreeGroup.lift_apply_of, Bool.false_eq_true, if_false, rep_of_false, repS_val]
      ext i j; fin_cases i <;> fin_cases j <;> simp [SqU, Sq, Cq, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
    · simp only [lamQ, Mq, FreeGroup.lift_apply_of, if_true, rep_of_true, repT_val]
      ext i j; fin_cases i <;> fin_cases j <;> simp [TqU, Tq, Cq, rT, Matrix.mul_apply, Fin.sum_univ_two, hu] <;> ring
  | inv_of b ih =>
    set x : Word := FreeGroup.of b
    have i1 : (rep u x).1 * (rep u x⁻¹).1 = 1 := by
      rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]; rfl
    have m1 : (Mq u x⁻¹).val * (Mq u x).val = 1 := by
      rw [← Units.val_mul, ← map_mul, inv_mul_cancel, map_one, Units.val_one]
    have l1 : ((lamQ u x⁻¹ : Kˣ) : K) * (lamQ u x : Kˣ) = 1 := by
      rw [← Units.val_mul, ← map_mul, inv_mul_cancel, map_one, Units.val_one]
    calc ((lamQ u x⁻¹ : Kˣ) : K) • (Cq u * (rep u x⁻¹).1)
        = ((lamQ u x⁻¹ : Kˣ) : K) • (((Mq u x⁻¹ : (Matrix (Fin 2) (Fin 2) K)ˣ) : Matrix _ _ K) *
            (((Mq u x : (Matrix (Fin 2) (Fin 2) K)ˣ) : Matrix _ _ K) * Cq u) * (rep u x⁻¹).1) := by
          rw [← Matrix.mul_assoc _ _ (Cq u), m1, Matrix.one_mul]
      _ = ((lamQ u x⁻¹ : Kˣ) : K) • (((Mq u x⁻¹ : (Matrix (Fin 2) (Fin 2) K)ˣ) : Matrix _ _ K) *
            (((lamQ u x : Kˣ) : K) • (Cq u * (rep u x).1)) * (rep u x⁻¹).1) := by rw [ih]
      _ = _ := by
          rw [Matrix.mul_smul, Matrix.smul_mul, smul_smul, l1, one_smul]
          simp only [Matrix.mul_assoc, i1, Matrix.mul_one]
  | mul x y hx hy =>
    rw [map_mul (lamQ u), map_mul (Mq u), Units.val_mul, Units.val_mul, Heart.rep_mul, ← Matrix.mul_assoc,
      ← smul_smul, smul_comm ((lamQ u x : Kˣ) : K), ← Matrix.smul_mul, hx, Matrix.mul_assoc, ← Matrix.mul_smul, hy,
      Matrix.mul_assoc]

theorem Cq_mulVec (v : Fin 2 → K) : Cq u *ᵥ v = ![v 0, (u : K) * v 1] := by
  ext i; fin_cases i <;> simp [Cq, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- **Pont MGO, forme vectorielle** : si `v = ρ_u(g) e₁`, alors `lamQ g • (v₀, u v₁) = M_q(g) e₁`.
Le couple `(v₀, u v₁)` est donc, à un scalaire inversible près, le couple (numérateur, dénominateur)
du rationnel quantique `[g · ∞]_q` (avec `q = u²`). -/
theorem vec_rep (w : Word) :
    ((lamQ u w : Kˣ) : K) • ![((rep u w).1 *ᵥ ![1, 0]) 0, (u : K) * ((rep u w).1 *ᵥ ![1, 0]) 1] =
      (Mq u w).val *ᵥ ![1, 0] := by
  have h : (((lamQ u w : Kˣ) : K) • (Cq u * (rep u w).1)) *ᵥ (![1, 0] : Fin 2 → K) =
      ((Mq u w).val * Cq u) *ᵥ ![1, 0] := by rw [conj_rep]
  rw [Matrix.smul_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Cq_mulVec, Cq_mulVec] at h
  simpa using h

/-- Conséquence projective : `(v₀, u v₁)` et `M_q(g) e₁` sont colinéaires. -/
theorem det_zero (w : Word) :
    ((rep u w).1 *ᵥ ![1, 0]) 0 * ((Mq u w).val *ᵥ ![1, 0]) 1 =
      (u : K) * ((rep u w).1 *ᵥ ![1, 0]) 1 * ((Mq u w).val *ᵥ ![1, 0]) 0 := by
  rw [← vec_rep]; simp; ring

end Field
end QRational
end Obstruction

#print axioms Obstruction.QRational.conj_rep
#print axioms Obstruction.QRational.vec_rep
#print axioms Obstruction.QRational.det_zero
