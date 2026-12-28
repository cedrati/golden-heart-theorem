/-
Six cœurs de plus (pas 2/3, 1/2, 6/7, 3/4, 8/9 avec deux départs, 5/9) : h23, h12, h67, h34, h89, h89b, h59
Fichier engendré par `gen.py` et `mk.py` (research/8-lean-tables), puis vérifié par Lean : chaque produit de matrices est calculé
par petites étapes. Méthode : le théorème général de la graine, `seed_laurent` (Seed.lean).
-/
import Seed
namespace Obstruction
namespace NewHearts
open Matrix Golden F3 Heart

section Field
variable {K : Type*} [Field K] (u : Kˣ)

theorem rS1 : (rep u wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; exact repS_val

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

theorem rT_m8 : (rep u (wT ^ (-8 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      0,
      (u : K) ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m7 : (rep u (wT ^ (-7 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 7,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      0,
      (u : K) ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m6 : (rep u (wT ^ (-6 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 6,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      0,
      (u : K) ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m5 : (rep u (wT ^ (-5 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 5,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4;
      0,
      (u : K) ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m4 : (rep u (wT ^ (-4 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 4,
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      0,
      (u : K) ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m3 : (rep u (wT ^ (-3 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 3,
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2;
      0,
      (u : K) ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m2 : (rep u (wT ^ (-2 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 2,
      -(u : K) - (u : K)⁻¹;
      0,
      (u : K) ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_m1 : (rep u (wT ^ (-1 : ℤ))).1 =
    !![(u : K)⁻¹,
      -1;
      0,
      (u : K)] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_2 : (rep u (wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 2,
      (u : K) + (u : K)⁻¹;
      0,
      (u : K)⁻¹ ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_3 : (rep u (wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 3,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2;
      0,
      (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_4 : (rep u (wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 4,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      0,
      (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_5 : (rep u (wT ^ (5 : ℤ))).1 =
    !![(u : K) ^ 5,
      (u : K) ^ 4 + (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      0,
      (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_6 : (rep u (wT ^ (6 : ℤ))).1 =
    !![(u : K) ^ 6,
      (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      0,
      (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_7 : (rep u (wT ^ (7 : ℤ))).1 =
    !![(u : K) ^ 7,
      (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      0,
      (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem rT_8 : (rep u (wT ^ (8 : ℤ))).1 =
    !![(u : K) ^ 8,
      (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      0,
      (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h
  rw [rep_Tz u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)

theorem h23_w1_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h23_w1_2 : (rep u (wS * wT ^ (-8 : ℤ))).1 =
    !![0,
      -(u : K) ^ 8;
      (u : K)⁻¹ ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_1 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_3 : (rep u (wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![-(u : K) ^ 8,
      0;
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_4 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![-(u : K) ^ 3,
      (u : K) ^ 12 + (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4;
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_3 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_5 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4,
      (u : K) ^ 3;
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_6 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![(u : K) ^ 18 + (u : K) ^ 16 + (u : K) ^ 14 + (u : K) ^ 12 + (u : K) ^ 10,
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 5 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 15 * (u : K) ^ 8 + 20 * (u : K) ^ 6 + 24 * (u : K) ^ 4 + 26 * (u : K) ^ 2 + 27 + 26 * (u : K)⁻¹ ^ 2 + 24 * (u : K)⁻¹ ^ 4 + 20 * (u : K)⁻¹ ^ 6 + 15 * (u : K)⁻¹ ^ 8 + 11 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_5 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_7 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![(u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 18 - (u : K) ^ 16 - (u : K) ^ 14 - (u : K) ^ 12 - (u : K) ^ 10;
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 15 * (u : K) ^ 8 + 20 * (u : K) ^ 6 + 24 * (u : K) ^ 4 + 26 * (u : K) ^ 2 + 27 + 26 * (u : K)⁻¹ ^ 2 + 24 * (u : K)⁻¹ ^ 4 + 20 * (u : K)⁻¹ ^ 6 + 15 * (u : K)⁻¹ ^ 8 + 11 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 17 - 2 * (u : K) ^ 15 - 3 * (u : K) ^ 13 - 4 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 5 * (u : K) ^ 5 - 4 * (u : K) ^ 3 - 4 * (u : K) - 3 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w1_8 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 19 + 2 * (u : K) ^ 17 + 3 * (u : K) ^ 15 + 4 * (u : K) ^ 13 + 5 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 2 * (u : K) ^ 3 + (u : K) + (u : K)⁻¹,
      (u : K) ^ 18 + 2 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 9 * (u : K) ^ 6 + 7 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 15 * (u : K) ^ 10 + 20 * (u : K) ^ 8 + 24 * (u : K) ^ 6 + 26 * (u : K) ^ 4 + 27 * (u : K) ^ 2 + 26 + 24 * (u : K)⁻¹ ^ 2 + 20 * (u : K)⁻¹ ^ 4 + 15 * (u : K)⁻¹ ^ 6 + 11 * (u : K)⁻¹ ^ 8 + 7 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 21 * (u : K) ^ 9 + 30 * (u : K) ^ 7 + 39 * (u : K) ^ 5 + 45 * (u : K) ^ 3 + 49 * (u : K) + 49 * (u : K)⁻¹ + 47 * (u : K)⁻¹ ^ 3 + 42 * (u : K)⁻¹ ^ 5 + 34 * (u : K)⁻¹ ^ 7 + 26 * (u : K)⁻¹ ^ 9 + 18 * (u : K)⁻¹ ^ 11 + 11 * (u : K)⁻¹ ^ 13 + 6 * (u : K)⁻¹ ^ 15 + 3 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w1_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h23_w2_2 : (rep u (wS * wT ^ (-8 : ℤ))).1 =
    !![0,
      -(u : K) ^ 8;
      (u : K)⁻¹ ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_1 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_3 : (rep u (wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![-(u : K) ^ 8,
      0;
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_4 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![-(u : K) ^ 12,
      -(u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5;
      -(u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K) ^ 10 - 2 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 4 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_3 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_5 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![-(u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5,
      (u : K) ^ 12;
      -(u : K) ^ 10 - 2 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 4 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_6 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![-(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹,
      (u : K) ^ 18 + (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1;
      -(u : K) ^ 4 - 2 * (u : K) ^ 2 - 3 - 4 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 4 * (u : K)⁻¹ ^ 10 - 3 * (u : K)⁻¹ ^ 12 - 2 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 4 * (u : K) ^ 13 + 7 * (u : K) ^ 11 + 11 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 19 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 23 * (u : K) + 23 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 15 * (u : K)⁻¹ ^ 7 + 11 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_5 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_7 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![(u : K) ^ 18 + (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1,
      (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹;
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 4 * (u : K) ^ 13 + 7 * (u : K) ^ 11 + 11 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 19 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 23 * (u : K) + 23 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 15 * (u : K)⁻¹ ^ 7 + 11 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      (u : K) ^ 4 + 2 * (u : K) ^ 2 + 3 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_8 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 20 + (u : K) ^ 18 + 2 * (u : K) ^ 16 + 3 * (u : K) ^ 14 + 4 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + (u : K) ^ 2,
      (u : K) ^ 19 + 2 * (u : K) ^ 17 + 3 * (u : K) ^ 15 + 5 * (u : K) ^ 13 + 7 * (u : K) ^ 11 + 8 * (u : K) ^ 9 + 8 * (u : K) ^ 7 + 7 * (u : K) ^ 5 + 6 * (u : K) ^ 3 + 4 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 19 + 2 * (u : K) ^ 17 + 4 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 11 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 19 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 23 * (u : K) ^ 3 + 23 * (u : K) + 21 * (u : K)⁻¹ + 18 * (u : K)⁻¹ ^ 3 + 15 * (u : K)⁻¹ ^ 5 + 11 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 11 * (u : K) ^ 12 + 18 * (u : K) ^ 10 + 26 * (u : K) ^ 8 + 34 * (u : K) ^ 6 + 41 * (u : K) ^ 4 + 46 * (u : K) ^ 2 + 48 + 47 * (u : K)⁻¹ ^ 2 + 43 * (u : K)⁻¹ ^ 4 + 37 * (u : K)⁻¹ ^ 6 + 30 * (u : K)⁻¹ ^ 8 + 22 * (u : K)⁻¹ ^ 10 + 15 * (u : K)⁻¹ ^ 12 + 9 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + 2 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_9 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![(u : K) ^ 19 + 2 * (u : K) ^ 17 + 3 * (u : K) ^ 15 + 5 * (u : K) ^ 13 + 7 * (u : K) ^ 11 + 8 * (u : K) ^ 9 + 8 * (u : K) ^ 7 + 7 * (u : K) ^ 5 + 6 * (u : K) ^ 3 + 4 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 20 - (u : K) ^ 18 - 2 * (u : K) ^ 16 - 3 * (u : K) ^ 14 - 4 * (u : K) ^ 12 - 4 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - (u : K) ^ 2;
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 11 * (u : K) ^ 12 + 18 * (u : K) ^ 10 + 26 * (u : K) ^ 8 + 34 * (u : K) ^ 6 + 41 * (u : K) ^ 4 + 46 * (u : K) ^ 2 + 48 + 47 * (u : K)⁻¹ ^ 2 + 43 * (u : K)⁻¹ ^ 4 + 37 * (u : K)⁻¹ ^ 6 + 30 * (u : K)⁻¹ ^ 8 + 22 * (u : K)⁻¹ ^ 10 + 15 * (u : K)⁻¹ ^ 12 + 9 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + 2 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 19 - 2 * (u : K) ^ 17 - 4 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 11 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 19 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 23 * (u : K) ^ 3 - 23 * (u : K) - 21 * (u : K)⁻¹ - 18 * (u : K)⁻¹ ^ 3 - 15 * (u : K)⁻¹ ^ 5 - 11 * (u : K)⁻¹ ^ 7 - 7 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - 2 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_w2_10 : (rep u (wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (1 : ℤ))).1 =
    !![(u : K) ^ 20 + 2 * (u : K) ^ 18 + 3 * (u : K) ^ 16 + 5 * (u : K) ^ 14 + 7 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 8 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2,
      (u : K) ^ 17 + (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 11 * (u : K) ^ 13 + 18 * (u : K) ^ 11 + 26 * (u : K) ^ 9 + 34 * (u : K) ^ 7 + 41 * (u : K) ^ 5 + 46 * (u : K) ^ 3 + 48 * (u : K) + 47 * (u : K)⁻¹ + 43 * (u : K)⁻¹ ^ 3 + 37 * (u : K)⁻¹ ^ 5 + 30 * (u : K)⁻¹ ^ 7 + 22 * (u : K)⁻¹ ^ 9 + 15 * (u : K)⁻¹ ^ 11 + 9 * (u : K)⁻¹ ^ 13 + 5 * (u : K)⁻¹ ^ 15 + 2 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19,
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 4 * (u : K) ^ 12 + 7 * (u : K) ^ 10 + 11 * (u : K) ^ 8 + 15 * (u : K) ^ 6 + 19 * (u : K) ^ 4 + 23 * (u : K) ^ 2 + 25 + 26 * (u : K)⁻¹ ^ 2 + 25 * (u : K)⁻¹ ^ 4 + 22 * (u : K)⁻¹ ^ 6 + 19 * (u : K)⁻¹ ^ 8 + 15 * (u : K)⁻¹ ^ 10 + 11 * (u : K)⁻¹ ^ 12 + 7 * (u : K)⁻¹ ^ 14 + 4 * (u : K)⁻¹ ^ 16 + 2 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_w2_9 u hd, rT_1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h23_wp_2 : (rep u (wS * wT ^ (-2 : ℤ))).1 =
    !![0,
      -(u : K) ^ 2;
      (u : K)⁻¹ ^ 2,
      -(u : K) - (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_1 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_3 : (rep u (wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 2,
      0;
      -(u : K) - (u : K)⁻¹,
      -(u : K)⁻¹ ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_4 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![-(u : K) ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      -(u : K) ^ 7 - (u : K) ^ 5,
      -(u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_3 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_5 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      (u : K) ^ 8;
      -(u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + (u : K) ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_6 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![-(u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 16 + (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 5 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 6 + 5 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -(u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16,
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 7 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 11 * (u : K) ^ 3 + 12 * (u : K) + 13 * (u : K)⁻¹ + 12 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_5 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_7 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![(u : K) ^ 16 + (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 5 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 6 + 5 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11;
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 7 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 11 * (u : K) ^ 3 + 12 * (u : K) + 13 * (u : K)⁻¹ + 12 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_8 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 18 + (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 5 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 12 * (u : K) + 11 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13;
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 5 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 13 * (u : K) + 12 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 12 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 20 * (u : K) ^ 4 + 23 * (u : K) ^ 2 + 25 + 25 * (u : K)⁻¹ ^ 2 + 23 * (u : K)⁻¹ ^ 4 + 20 * (u : K)⁻¹ ^ 6 + 16 * (u : K)⁻¹ ^ 8 + 12 * (u : K)⁻¹ ^ 10 + 8 * (u : K)⁻¹ ^ 12 + 5 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_9 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![(u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 5 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 12 * (u : K) + 11 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 18 - (u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 4 * (u : K) ^ 10 - 5 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 6 * (u : K) ^ 4 - 6 * (u : K) ^ 2 - 5 - 4 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8;
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 12 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 20 * (u : K) ^ 4 + 23 * (u : K) ^ 2 + 25 + 25 * (u : K)⁻¹ ^ 2 + 23 * (u : K)⁻¹ ^ 4 + 20 * (u : K)⁻¹ ^ 6 + 16 * (u : K)⁻¹ ^ 8 + 12 * (u : K)⁻¹ ^ 10 + 8 * (u : K)⁻¹ ^ 12 + 5 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 17 - 2 * (u : K) ^ 15 - 3 * (u : K) ^ 13 - 5 * (u : K) ^ 11 - 7 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 13 * (u : K) - 12 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 6 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_10 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 18 - (u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 4 * (u : K) ^ 10 - 5 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 6 * (u : K) ^ 4 - 6 * (u : K) ^ 2 - 5 - 4 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      -(u : K) ^ 17 - 2 * (u : K) ^ 15 - 3 * (u : K) ^ 13 - 5 * (u : K) ^ 11 - 7 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 12 * (u : K) - 11 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 6 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 17 - 2 * (u : K) ^ 15 - 3 * (u : K) ^ 13 - 5 * (u : K) ^ 11 - 7 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 13 * (u : K) - 12 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 6 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 8 * (u : K) ^ 10 - 12 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 20 * (u : K) ^ 4 - 23 * (u : K) ^ 2 - 25 - 25 * (u : K)⁻¹ ^ 2 - 23 * (u : K)⁻¹ ^ 4 - 20 * (u : K)⁻¹ ^ 6 - 16 * (u : K)⁻¹ ^ 8 - 12 * (u : K)⁻¹ ^ 10 - 8 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wp_11 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 17 - 2 * (u : K) ^ 15 - 3 * (u : K) ^ 13 - 5 * (u : K) ^ 11 - 7 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 12 * (u : K) - 11 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 6 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 18 + (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8;
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 8 * (u : K) ^ 10 - 12 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 20 * (u : K) ^ 4 - 23 * (u : K) ^ 2 - 25 - 25 * (u : K)⁻¹ ^ 2 - 23 * (u : K)⁻¹ ^ 4 - 20 * (u : K)⁻¹ ^ 6 - 16 * (u : K)⁻¹ ^ 8 - 12 * (u : K)⁻¹ ^ 10 - 8 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 5 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 13 * (u : K) + 12 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h23_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 8,
      -(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      (u : K)⁻¹ ^ 9,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_2 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![-(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8;
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      -(u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![-(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_4 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ))).1 =
    !![(u : K) ^ 19 + 2 * (u : K) ^ 17 + 3 * (u : K) ^ 15 + 4 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 14 * (u : K) ^ 10 + 18 * (u : K) ^ 8 + 22 * (u : K) ^ 6 + 25 * (u : K) ^ 4 + 26 * (u : K) ^ 2 + 26 + 25 * (u : K)⁻¹ ^ 2 + 22 * (u : K)⁻¹ ^ 4 + 18 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18;
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 10 * (u : K) ^ 9 + 14 * (u : K) ^ 7 + 18 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 24 * (u : K) + 25 * (u : K)⁻¹ + 24 * (u : K)⁻¹ ^ 3 + 22 * (u : K)⁻¹ ^ 5 + 18 * (u : K)⁻¹ ^ 7 + 14 * (u : K)⁻¹ ^ 9 + 10 * (u : K)⁻¹ ^ 11 + 7 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + 2 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_6 u hd, rT_7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ) * wS)).1 =
    !![(u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 14 * (u : K) ^ 10 + 18 * (u : K) ^ 8 + 22 * (u : K) ^ 6 + 25 * (u : K) ^ 4 + 26 * (u : K) ^ 2 + 26 + 25 * (u : K)⁻¹ ^ 2 + 22 * (u : K)⁻¹ ^ 4 + 18 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 19 - 2 * (u : K) ^ 17 - 3 * (u : K) ^ 15 - 4 * (u : K) ^ 13 - 4 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 10 * (u : K) ^ 9 + 14 * (u : K) ^ 7 + 18 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 24 * (u : K) + 25 * (u : K)⁻¹ + 24 * (u : K)⁻¹ ^ 3 + 22 * (u : K)⁻¹ ^ 5 + 18 * (u : K)⁻¹ ^ 7 + 14 * (u : K)⁻¹ ^ 9 + 10 * (u : K)⁻¹ ^ 11 + 7 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + 2 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19,
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 4 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 19 - 2 * (u : K) ^ 17 - 3 * (u : K) ^ 15 - 4 * (u : K) ^ 13 - 4 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 14 * (u : K) ^ 10 - 18 * (u : K) ^ 8 - 22 * (u : K) ^ 6 - 25 * (u : K) ^ 4 - 26 * (u : K) ^ 2 - 26 - 25 * (u : K)⁻¹ ^ 2 - 22 * (u : K)⁻¹ ^ 4 - 18 * (u : K)⁻¹ ^ 6 - 14 * (u : K)⁻¹ ^ 8 - 10 * (u : K)⁻¹ ^ 10 - 7 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18;
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 4 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 10 * (u : K) ^ 9 - 14 * (u : K) ^ 7 - 18 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 24 * (u : K) - 25 * (u : K)⁻¹ - 24 * (u : K)⁻¹ ^ 3 - 22 * (u : K)⁻¹ ^ 5 - 18 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 10 * (u : K)⁻¹ ^ 11 - 7 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - 2 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 14 * (u : K) ^ 10 - 18 * (u : K) ^ 8 - 22 * (u : K) ^ 6 - 25 * (u : K) ^ 4 - 26 * (u : K) ^ 2 - 26 - 25 * (u : K)⁻¹ ^ 2 - 22 * (u : K)⁻¹ ^ 4 - 18 * (u : K)⁻¹ ^ 6 - 14 * (u : K)⁻¹ ^ 8 - 10 * (u : K)⁻¹ ^ 10 - 7 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 19 + 2 * (u : K) ^ 17 + 3 * (u : K) ^ 15 + 4 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 10 * (u : K) ^ 9 - 14 * (u : K) ^ 7 - 18 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 24 * (u : K) - 25 * (u : K)⁻¹ - 24 * (u : K)⁻¹ ^ 3 - 22 * (u : K)⁻¹ ^ 5 - 18 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 10 * (u : K)⁻¹ ^ 11 - 7 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - 2 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h23_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 10 * (u : K) ^ 11 - 14 * (u : K) ^ 9 - 18 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 25 * (u : K) ^ 3 - 26 * (u : K) - 26 * (u : K)⁻¹ - 25 * (u : K)⁻¹ ^ 3 - 22 * (u : K)⁻¹ ^ 5 - 18 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 10 * (u : K)⁻¹ ^ 11 - 7 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - 2 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 20 + 3 * (u : K) ^ 18 + 6 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 14 * (u : K) ^ 12 + 18 * (u : K) ^ 10 + 22 * (u : K) ^ 8 + 26 * (u : K) ^ 6 + 28 * (u : K) ^ 4 + 29 * (u : K) ^ 2 + 28 + 26 * (u : K)⁻¹ ^ 2 + 22 * (u : K)⁻¹ ^ 4 + 18 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18;
      -(u : K) ^ 14 - 3 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 10 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 18 * (u : K) ^ 4 - 22 * (u : K) ^ 2 - 24 - 25 * (u : K)⁻¹ ^ 2 - 24 * (u : K)⁻¹ ^ 4 - 22 * (u : K)⁻¹ ^ 6 - 18 * (u : K)⁻¹ ^ 8 - 14 * (u : K)⁻¹ ^ 10 - 10 * (u : K)⁻¹ ^ 12 - 7 * (u : K)⁻¹ ^ 14 - 4 * (u : K)⁻¹ ^ 16 - 2 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 6 * (u : K) ^ 13 + 10 * (u : K) ^ 11 + 14 * (u : K) ^ 9 + 18 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 25 * (u : K) ^ 3 + 27 * (u : K) + 27 * (u : K)⁻¹ + 25 * (u : K)⁻¹ ^ 3 + 22 * (u : K)⁻¹ ^ 5 + 18 * (u : K)⁻¹ ^ 7 + 14 * (u : K)⁻¹ ^ 9 + 10 * (u : K)⁻¹ ^ 11 + 7 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + 2 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h23_wq_10 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h12_w1_2 : (rep u (wS * wT ^ (-7 : ℤ))).1 =
    !![0,
      -(u : K) ^ 7;
      (u : K)⁻¹ ^ 7,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_1 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_3 : (rep u (wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7,
      0;
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_4 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![-(u : K) ^ 2,
      (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3;
      -(u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_3 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_5 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 2;
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_6 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 15 + (u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7,
      (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2;
      (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 5 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 18 * (u : K) + 18 * (u : K)⁻¹ + 17 * (u : K)⁻¹ ^ 3 + 14 * (u : K)⁻¹ ^ 5 + 11 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_5 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_7 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![(u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2,
      -(u : K) ^ 15 - (u : K) ^ 13 - (u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7;
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 18 * (u : K) + 18 * (u : K)⁻¹ + 17 * (u : K)⁻¹ ^ 3 + 14 * (u : K)⁻¹ ^ 5 + 11 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 14 - 2 * (u : K) ^ 12 - 3 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w1_8 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 17 + 2 * (u : K) ^ 15 + 3 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 2 * (u : K) ^ 5 + (u : K) ^ 3 + (u : K),
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 10 * (u : K) ^ 8 + 10 * (u : K) ^ 6 + 8 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 4 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 17 * (u : K) ^ 6 + 18 * (u : K) ^ 4 + 18 * (u : K) ^ 2 + 17 + 14 * (u : K)⁻¹ ^ 2 + 11 * (u : K)⁻¹ ^ 4 + 7 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 27 * (u : K) ^ 7 + 37 * (u : K) ^ 5 + 44 * (u : K) ^ 3 + 48 * (u : K) + 49 * (u : K)⁻¹ + 45 * (u : K)⁻¹ ^ 3 + 39 * (u : K)⁻¹ ^ 5 + 30 * (u : K)⁻¹ ^ 7 + 21 * (u : K)⁻¹ ^ 9 + 13 * (u : K)⁻¹ ^ 11 + 7 * (u : K)⁻¹ ^ 13 + 3 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w1_7 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h12_w2_2 : (rep u (wS * wT ^ (-7 : ℤ))).1 =
    !![0,
      -(u : K) ^ 7;
      (u : K)⁻¹ ^ 7,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_1 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_3 : (rep u (wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7,
      0;
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_4 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![-(u : K) ^ 10,
      -(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5;
      -(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 3 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_3 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_5 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![-(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5,
      (u : K) ^ 10;
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 3 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_6 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![-(u : K) ^ 3 - (u : K) - (u : K)⁻¹,
      (u : K) ^ 16 + (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1;
      -(u : K) ^ 2 - 2 - 3 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16,
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 17 * (u : K) + 17 * (u : K)⁻¹ + 15 * (u : K)⁻¹ ^ 3 + 13 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_5 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_7 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![(u : K) ^ 16 + (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹;
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 17 * (u : K) + 17 * (u : K)⁻¹ + 15 * (u : K)⁻¹ ^ 3 + 13 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K) ^ 2 + 2 + 3 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_8 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![(u : K) ^ 13 + (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 18 - 2 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 6 * (u : K) ^ 12 - 8 * (u : K) ^ 10 - 9 * (u : K) ^ 8 - 8 * (u : K) ^ 6 - 7 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 3 - (u : K)⁻¹ ^ 2;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 10 * (u : K) ^ 4 + 13 * (u : K) ^ 2 + 16 + 17 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 15 * (u : K)⁻¹ ^ 6 + 13 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 21 * (u : K) ^ 9 - 30 * (u : K) ^ 7 - 38 * (u : K) ^ 5 - 44 * (u : K) ^ 3 - 47 * (u : K) - 46 * (u : K)⁻¹ - 42 * (u : K)⁻¹ ^ 3 - 35 * (u : K)⁻¹ ^ 5 - 27 * (u : K)⁻¹ ^ 7 - 19 * (u : K)⁻¹ ^ 9 - 12 * (u : K)⁻¹ ^ 11 - 6 * (u : K)⁻¹ ^ 13 - 3 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_7 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_9 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![-(u : K) ^ 18 - 2 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 6 * (u : K) ^ 12 - 8 * (u : K) ^ 10 - 9 * (u : K) ^ 8 - 8 * (u : K) ^ 6 - 7 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 3 - (u : K)⁻¹ ^ 2,
      -(u : K) ^ 13 - (u : K) ^ 11 - 2 * (u : K) ^ 9 - 3 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 21 * (u : K) ^ 9 - 30 * (u : K) ^ 7 - 38 * (u : K) ^ 5 - 44 * (u : K) ^ 3 - 47 * (u : K) - 46 * (u : K)⁻¹ - 42 * (u : K)⁻¹ ^ 3 - 35 * (u : K)⁻¹ ^ 5 - 27 * (u : K)⁻¹ ^ 7 - 19 * (u : K)⁻¹ ^ 9 - 12 * (u : K)⁻¹ ^ 11 - 6 * (u : K)⁻¹ ^ 13 - 3 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 7 * (u : K) ^ 6 - 10 * (u : K) ^ 4 - 13 * (u : K) ^ 2 - 16 - 17 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 15 * (u : K)⁻¹ ^ 6 - 13 * (u : K)⁻¹ ^ 8 - 10 * (u : K)⁻¹ ^ 10 - 7 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_10 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 13 - (u : K) ^ 11 - 2 * (u : K) ^ 9 - 3 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      (u : K) ^ 18 + 2 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 8 * (u : K) ^ 6 + 7 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 3 + (u : K)⁻¹ ^ 2;
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 7 * (u : K) ^ 6 - 10 * (u : K) ^ 4 - 13 * (u : K) ^ 2 - 16 - 17 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 15 * (u : K)⁻¹ ^ 6 - 13 * (u : K)⁻¹ ^ 8 - 10 * (u : K)⁻¹ ^ 10 - 7 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - 2 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 21 * (u : K) ^ 9 + 30 * (u : K) ^ 7 + 38 * (u : K) ^ 5 + 44 * (u : K) ^ 3 + 47 * (u : K) + 46 * (u : K)⁻¹ + 42 * (u : K)⁻¹ ^ 3 + 35 * (u : K)⁻¹ ^ 5 + 27 * (u : K)⁻¹ ^ 7 + 19 * (u : K)⁻¹ ^ 9 + 12 * (u : K)⁻¹ ^ 11 + 6 * (u : K)⁻¹ ^ 13 + 3 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_w2_11 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS)).1 =
    !![(u : K) ^ 18 + 2 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 8 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 8 * (u : K) ^ 6 + 7 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 3 + (u : K)⁻¹ ^ 2,
      (u : K) ^ 13 + (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 21 * (u : K) ^ 9 + 30 * (u : K) ^ 7 + 38 * (u : K) ^ 5 + 44 * (u : K) ^ 3 + 47 * (u : K) + 46 * (u : K)⁻¹ + 42 * (u : K)⁻¹ ^ 3 + 35 * (u : K)⁻¹ ^ 5 + 27 * (u : K)⁻¹ ^ 7 + 19 * (u : K)⁻¹ ^ 9 + 12 * (u : K)⁻¹ ^ 11 + 6 * (u : K)⁻¹ ^ 13 + 3 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 10 * (u : K) ^ 4 + 13 * (u : K) ^ 2 + 16 + 17 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 15 * (u : K)⁻¹ ^ 6 + 13 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 7 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + 2 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_w2_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h12_wp_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 3,
      (u : K) ^ 2 + 1;
      (u : K) ^ 2,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_2 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 2 + 1,
      -(u : K) ^ 3;
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![(u : K) ^ 8 + (u : K) ^ 6,
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 2 * (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_4 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![(u : K) ^ 7 + 2 * (u : K) ^ 5 + 2 * (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      -(u : K) ^ 8 - (u : K) ^ 6;
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![(u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 5 * (u : K) ^ 10 - 7 * (u : K) ^ 8 - 9 * (u : K) ^ 6 - 10 * (u : K) ^ 4 - 11 * (u : K) ^ 2 - 11 - 10 * (u : K)⁻¹ ^ 2 - 8 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12;
      (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 4 * (u : K) ^ 11 - 6 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 12 * (u : K) ^ 5 - 14 * (u : K) ^ 3 - 16 * (u : K) - 17 * (u : K)⁻¹ - 16 * (u : K)⁻¹ ^ 3 - 14 * (u : K)⁻¹ ^ 5 - 11 * (u : K)⁻¹ ^ 7 - 8 * (u : K)⁻¹ ^ 9 - 5 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_6 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![-(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 5 * (u : K) ^ 10 - 7 * (u : K) ^ 8 - 9 * (u : K) ^ 6 - 10 * (u : K) ^ 4 - 11 * (u : K) ^ 2 - 11 - 10 * (u : K)⁻¹ ^ 2 - 8 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      -(u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 4 * (u : K) ^ 11 - 6 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 12 * (u : K) ^ 5 - 14 * (u : K) ^ 3 - 16 * (u : K) - 17 * (u : K)⁻¹ - 16 * (u : K)⁻¹ ^ 3 - 14 * (u : K)⁻¹ ^ 5 - 11 * (u : K)⁻¹ ^ 7 - 8 * (u : K)⁻¹ ^ 9 - 5 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      -(u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - 2 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 13 - 2 * (u : K) ^ 11 - 3 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 7 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 10 * (u : K) - 11 * (u : K)⁻¹ - 11 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 6 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - 2 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 15 * (u : K) ^ 10 + 21 * (u : K) ^ 8 + 26 * (u : K) ^ 6 + 30 * (u : K) ^ 4 + 31 * (u : K) ^ 2 + 30 + 27 * (u : K)⁻¹ ^ 2 + 22 * (u : K)⁻¹ ^ 4 + 16 * (u : K)⁻¹ ^ 6 + 11 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 9 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 14 - 16 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 16 * (u : K)⁻¹ ^ 6 - 14 * (u : K)⁻¹ ^ 8 - 11 * (u : K)⁻¹ ^ 10 - 8 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 12 * (u : K) ^ 11 + 19 * (u : K) ^ 9 + 27 * (u : K) ^ 7 + 35 * (u : K) ^ 5 + 42 * (u : K) ^ 3 + 46 * (u : K) + 47 * (u : K)⁻¹ + 44 * (u : K)⁻¹ ^ 3 + 38 * (u : K)⁻¹ ^ 5 + 30 * (u : K)⁻¹ ^ 7 + 22 * (u : K)⁻¹ ^ 9 + 14 * (u : K)⁻¹ ^ 11 + 8 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_8 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 15 * (u : K) ^ 10 + 21 * (u : K) ^ 8 + 26 * (u : K) ^ 6 + 30 * (u : K) ^ 4 + 31 * (u : K) ^ 2 + 30 + 27 * (u : K)⁻¹ ^ 2 + 22 * (u : K)⁻¹ ^ 4 + 16 * (u : K)⁻¹ ^ 6 + 11 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      (u : K) ^ 13 + 2 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 7 * (u : K) ^ 5 + 9 * (u : K) ^ 3 + 10 * (u : K) + 11 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15;
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 12 * (u : K) ^ 11 + 19 * (u : K) ^ 9 + 27 * (u : K) ^ 7 + 35 * (u : K) ^ 5 + 42 * (u : K) ^ 3 + 46 * (u : K) + 47 * (u : K)⁻¹ + 44 * (u : K)⁻¹ ^ 3 + 38 * (u : K)⁻¹ ^ 5 + 30 * (u : K)⁻¹ ^ 7 + 22 * (u : K)⁻¹ ^ 9 + 14 * (u : K)⁻¹ ^ 11 + 8 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 9 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 14 + 16 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 16 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 11 * (u : K)⁻¹ ^ 10 + 8 * (u : K)⁻¹ ^ 12 + 5 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS)).1 =
    !![(u : K) ^ 13 + 2 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 7 * (u : K) ^ 5 + 9 * (u : K) ^ 3 + 10 * (u : K) + 11 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 15 * (u : K) ^ 10 - 21 * (u : K) ^ 8 - 26 * (u : K) ^ 6 - 30 * (u : K) ^ 4 - 31 * (u : K) ^ 2 - 30 - 27 * (u : K)⁻¹ ^ 2 - 22 * (u : K)⁻¹ ^ 4 - 16 * (u : K)⁻¹ ^ 6 - 11 * (u : K)⁻¹ ^ 8 - 6 * (u : K)⁻¹ ^ 10 - 3 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 9 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 14 + 16 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 16 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 11 * (u : K)⁻¹ ^ 10 + 8 * (u : K)⁻¹ ^ 12 + 5 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 12 * (u : K) ^ 11 - 19 * (u : K) ^ 9 - 27 * (u : K) ^ 7 - 35 * (u : K) ^ 5 - 42 * (u : K) ^ 3 - 46 * (u : K) - 47 * (u : K)⁻¹ - 44 * (u : K)⁻¹ ^ 3 - 38 * (u : K)⁻¹ ^ 5 - 30 * (u : K)⁻¹ ^ 7 - 22 * (u : K)⁻¹ ^ 9 - 14 * (u : K)⁻¹ ^ 11 - 8 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 15 * (u : K) ^ 10 - 21 * (u : K) ^ 8 - 26 * (u : K) ^ 6 - 30 * (u : K) ^ 4 - 31 * (u : K) ^ 2 - 30 - 27 * (u : K)⁻¹ ^ 2 - 22 * (u : K)⁻¹ ^ 4 - 16 * (u : K)⁻¹ ^ 6 - 11 * (u : K)⁻¹ ^ 8 - 6 * (u : K)⁻¹ ^ 10 - 3 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      -(u : K) ^ 13 - 2 * (u : K) ^ 11 - 3 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 7 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 10 * (u : K) - 11 * (u : K)⁻¹ - 11 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 6 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - 2 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15;
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 12 * (u : K) ^ 11 - 19 * (u : K) ^ 9 - 27 * (u : K) ^ 7 - 35 * (u : K) ^ 5 - 42 * (u : K) ^ 3 - 46 * (u : K) - 47 * (u : K)⁻¹ - 44 * (u : K)⁻¹ ^ 3 - 38 * (u : K)⁻¹ ^ 5 - 30 * (u : K)⁻¹ ^ 7 - 22 * (u : K)⁻¹ ^ 9 - 14 * (u : K)⁻¹ ^ 11 - 8 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 9 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 14 - 16 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 16 * (u : K)⁻¹ ^ 6 - 14 * (u : K)⁻¹ ^ 8 - 11 * (u : K)⁻¹ ^ 10 - 8 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wp_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 10 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 21 * (u : K) ^ 7 - 26 * (u : K) ^ 5 - 30 * (u : K) ^ 3 - 31 * (u : K) - 30 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 22 * (u : K)⁻¹ ^ 5 - 16 * (u : K)⁻¹ ^ 7 - 11 * (u : K)⁻¹ ^ 9 - 6 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 5 * (u : K) ^ 14 + 8 * (u : K) ^ 12 + 12 * (u : K) ^ 10 + 16 * (u : K) ^ 8 + 19 * (u : K) ^ 6 + 21 * (u : K) ^ 4 + 21 * (u : K) ^ 2 + 19 + 16 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 8 * (u : K)⁻¹ ^ 6 + 5 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12;
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 7 * (u : K) ^ 12 - 12 * (u : K) ^ 10 - 19 * (u : K) ^ 8 - 27 * (u : K) ^ 6 - 35 * (u : K) ^ 4 - 42 * (u : K) ^ 2 - 46 - 47 * (u : K)⁻¹ ^ 2 - 44 * (u : K)⁻¹ ^ 4 - 38 * (u : K)⁻¹ ^ 6 - 30 * (u : K)⁻¹ ^ 8 - 22 * (u : K)⁻¹ ^ 10 - 14 * (u : K)⁻¹ ^ 12 - 8 * (u : K)⁻¹ ^ 14 - 4 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 6 * (u : K) ^ 13 + 10 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 21 * (u : K) ^ 7 + 26 * (u : K) ^ 5 + 30 * (u : K) ^ 3 + 32 * (u : K) + 31 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 22 * (u : K)⁻¹ ^ 5 + 16 * (u : K)⁻¹ ^ 7 + 11 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wp_12 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h12_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 7,
      -(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K)⁻¹ ^ 8,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_2 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![-(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_4 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ))).1 =
    !![(u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 5 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      -(u : K) ^ 13 - 3 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 7 * (u : K) ^ 7 - 8 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 9 * (u : K) - 8 * (u : K)⁻¹ - 7 * (u : K)⁻¹ ^ 3 - 6 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11;
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 4 * (u : K) + 5 * (u : K)⁻¹ + 5 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 3 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 7 * (u : K) ^ 4 - 8 * (u : K) ^ 2 - 9 - 8 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_6 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 13 - 3 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 7 * (u : K) ^ 7 - 8 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 9 * (u : K) - 8 * (u : K)⁻¹ - 7 * (u : K)⁻¹ ^ 3 - 6 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      -(u : K) ^ 10 - 2 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 5 - 5 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12;
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 7 * (u : K) ^ 4 - 8 * (u : K) ^ 2 - 9 - 8 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      -(u : K) ^ 7 - 2 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 4 * (u : K) - 5 * (u : K)⁻¹ - 5 * (u : K)⁻¹ ^ 3 - 4 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 3 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![-(u : K) ^ 19 - 3 * (u : K) ^ 17 - 5 * (u : K) ^ 15 - 7 * (u : K) ^ 13 - 8 * (u : K) ^ 11 - 9 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 8 * (u : K) ^ 5 - 7 * (u : K) ^ 3 - 6 * (u : K) - 4 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 9 * (u : K) ^ 14 - 16 * (u : K) ^ 12 - 24 * (u : K) ^ 10 - 33 * (u : K) ^ 8 - 41 * (u : K) ^ 6 - 47 * (u : K) ^ 4 - 50 * (u : K) ^ 2 - 50 - 47 * (u : K)⁻¹ ^ 2 - 41 * (u : K)⁻¹ ^ 4 - 33 * (u : K)⁻¹ ^ 6 - 25 * (u : K)⁻¹ ^ 8 - 17 * (u : K)⁻¹ ^ 10 - 11 * (u : K)⁻¹ ^ 12 - 6 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18;
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 7 * (u : K) ^ 10 - 8 * (u : K) ^ 8 - 9 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 7 * (u : K) ^ 2 - 6 - 4 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 16 * (u : K) ^ 9 - 24 * (u : K) ^ 7 - 33 * (u : K) ^ 5 - 40 * (u : K) ^ 3 - 45 * (u : K) - 47 * (u : K)⁻¹ - 45 * (u : K)⁻¹ ^ 3 - 40 * (u : K)⁻¹ ^ 5 - 33 * (u : K)⁻¹ ^ 7 - 25 * (u : K)⁻¹ ^ 9 - 17 * (u : K)⁻¹ ^ 11 - 11 * (u : K)⁻¹ ^ 13 - 6 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_8 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 18 - 4 * (u : K) ^ 16 - 9 * (u : K) ^ 14 - 16 * (u : K) ^ 12 - 24 * (u : K) ^ 10 - 33 * (u : K) ^ 8 - 41 * (u : K) ^ 6 - 47 * (u : K) ^ 4 - 50 * (u : K) ^ 2 - 50 - 47 * (u : K)⁻¹ ^ 2 - 41 * (u : K)⁻¹ ^ 4 - 33 * (u : K)⁻¹ ^ 6 - 25 * (u : K)⁻¹ ^ 8 - 17 * (u : K)⁻¹ ^ 10 - 11 * (u : K)⁻¹ ^ 12 - 6 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 5 * (u : K) ^ 15 + 7 * (u : K) ^ 13 + 8 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 8 * (u : K) ^ 5 + 7 * (u : K) ^ 3 + 6 * (u : K) + 4 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 16 * (u : K) ^ 9 - 24 * (u : K) ^ 7 - 33 * (u : K) ^ 5 - 40 * (u : K) ^ 3 - 45 * (u : K) - 47 * (u : K)⁻¹ - 45 * (u : K)⁻¹ ^ 3 - 40 * (u : K)⁻¹ ^ 5 - 33 * (u : K)⁻¹ ^ 7 - 25 * (u : K)⁻¹ ^ 9 - 17 * (u : K)⁻¹ ^ 11 - 11 * (u : K)⁻¹ ^ 13 - 6 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 7 * (u : K) ^ 10 + 8 * (u : K) ^ 8 + 9 * (u : K) ^ 6 + 8 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 6 + 4 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h12_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 17 - 4 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 16 * (u : K) ^ 11 - 24 * (u : K) ^ 9 - 33 * (u : K) ^ 7 - 41 * (u : K) ^ 5 - 47 * (u : K) ^ 3 - 50 * (u : K) - 50 * (u : K)⁻¹ - 47 * (u : K)⁻¹ ^ 3 - 41 * (u : K)⁻¹ ^ 5 - 33 * (u : K)⁻¹ ^ 7 - 25 * (u : K)⁻¹ ^ 9 - 17 * (u : K)⁻¹ ^ 11 - 11 * (u : K)⁻¹ ^ 13 - 6 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 20 + 4 * (u : K) ^ 18 + 9 * (u : K) ^ 16 + 16 * (u : K) ^ 14 + 24 * (u : K) ^ 12 + 33 * (u : K) ^ 10 + 42 * (u : K) ^ 8 + 49 * (u : K) ^ 6 + 54 * (u : K) ^ 4 + 56 * (u : K) ^ 2 + 54 + 49 * (u : K)⁻¹ ^ 2 + 42 * (u : K)⁻¹ ^ 4 + 33 * (u : K)⁻¹ ^ 6 + 25 * (u : K)⁻¹ ^ 8 + 17 * (u : K)⁻¹ ^ 10 + 11 * (u : K)⁻¹ ^ 12 + 6 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18;
      -(u : K) ^ 14 - 4 * (u : K) ^ 12 - 9 * (u : K) ^ 10 - 16 * (u : K) ^ 8 - 24 * (u : K) ^ 6 - 33 * (u : K) ^ 4 - 40 * (u : K) ^ 2 - 45 - 47 * (u : K)⁻¹ ^ 2 - 45 * (u : K)⁻¹ ^ 4 - 40 * (u : K)⁻¹ ^ 6 - 33 * (u : K)⁻¹ ^ 8 - 25 * (u : K)⁻¹ ^ 10 - 17 * (u : K)⁻¹ ^ 12 - 11 * (u : K)⁻¹ ^ 14 - 6 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 16 * (u : K) ^ 11 + 24 * (u : K) ^ 9 + 33 * (u : K) ^ 7 + 41 * (u : K) ^ 5 + 47 * (u : K) ^ 3 + 51 * (u : K) + 51 * (u : K)⁻¹ + 47 * (u : K)⁻¹ ^ 3 + 41 * (u : K)⁻¹ ^ 5 + 33 * (u : K)⁻¹ ^ 7 + 25 * (u : K)⁻¹ ^ 9 + 17 * (u : K)⁻¹ ^ 11 + 11 * (u : K)⁻¹ ^ 13 + 6 * (u : K)⁻¹ ^ 15 + 3 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h12_wq_10 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h67_w1_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 2,
      (u : K);
      (u : K),
      1 + (u : K)⁻¹ ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_2 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![(u : K),
      -(u : K) ^ 2;
      1 + (u : K)⁻¹ ^ 2,
      -(u : K)] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ))).1 =
    !![(u : K)⁻¹,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1;
      (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      -(u : K) ^ 3 - (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_4 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 4 - (u : K) ^ 2 - 1,
      -(u : K)⁻¹;
      -(u : K) ^ 3 - (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![-(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2,
      -(u : K) ^ 5 - 2 * (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      -(u : K) ^ 5 - (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹,
      -(u : K) ^ 4 - 2 * (u : K) ^ 2 - 3 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_6 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 5 - 2 * (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2;
      -(u : K) ^ 4 - 2 * (u : K) ^ 2 - 3 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      (u : K) ^ 5 + (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS)).1 =
    !![(u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2,
      (u : K) ^ 5 + 2 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 5 + (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹,
      (u : K) ^ 4 + 2 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS)).1 =
    !![(u : K) ^ 5 + 2 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2;
      (u : K) ^ 4 + 2 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      -(u : K) ^ 5 - (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w1_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 7 + 2 * (u : K) ^ 5 + 2 * (u : K) ^ 3 + (u : K) + (u : K)⁻¹,
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 5 + 2 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w1_10 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h67_w2_2 : (rep u (wS * wT ^ (-5 : ℤ))).1 =
    !![0,
      -(u : K) ^ 5;
      (u : K)⁻¹ ^ 5,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w2_1 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w2_3 : (rep u (wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 5,
      0;
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w2_4 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![-(u : K),
      (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2;
      -1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w2_3 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_w2_5 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2,
      (u : K);
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h67_wp_2 : (rep u (wS * wT ^ (-2 : ℤ))).1 =
    !![0,
      -(u : K) ^ 2;
      (u : K)⁻¹ ^ 2,
      -(u : K) - (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_1 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_3 : (rep u (wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 2,
      0;
      -(u : K) - (u : K)⁻¹,
      -(u : K)⁻¹ ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_4 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![-(u : K) ^ 4,
      -(u : K) ^ 3 - (u : K);
      -(u : K) ^ 3 - (u : K),
      -(u : K) ^ 2 - 2 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_3 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_5 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 3 - (u : K),
      (u : K) ^ 4;
      -(u : K) ^ 2 - 2 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      (u : K) ^ 3 + (u : K)] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_6 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![-(u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      (u : K) ^ 8 + (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2;
      -(u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 4 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_5 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_7 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2,
      (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 4 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_8 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 10 + (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 4 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 8 + 3 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 9 + 9 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 5 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_9 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![(u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      -(u : K) ^ 10 - (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 1;
      (u : K) ^ 8 + 3 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 9 + 9 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 5 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 4 * (u : K) ^ 3 - 5 * (u : K) - 4 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_10 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 10 - (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 1,
      -(u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 4 * (u : K) ^ 3 - 4 * (u : K) - 3 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      -(u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 4 * (u : K) ^ 3 - 5 * (u : K) - 4 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K) ^ 8 - 3 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 7 * (u : K) ^ 2 - 9 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wp_11 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 4 * (u : K) ^ 3 - 4 * (u : K) - 3 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      (u : K) ^ 10 + (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1;
      -(u : K) ^ 8 - 3 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 7 * (u : K) ^ 2 - 9 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 4 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h67_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 4,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      (u : K)⁻¹ ^ 5,
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_2 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![-(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K)⁻¹ ^ 4;
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![-(u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      -(u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 5 + 2 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_4 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      (u : K) ^ 5 + 2 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K) ^ 10 + 3 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 9 * (u : K) ^ 4 + 10 * (u : K) ^ 2 + 10 + 9 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 6 * (u : K) ^ 3 + 8 * (u : K) + 9 * (u : K)⁻¹ + 8 * (u : K)⁻¹ ^ 3 + 7 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_6 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 10 + 3 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 9 * (u : K) ^ 4 + 10 * (u : K) ^ 2 + 10 + 9 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 11 - 2 * (u : K) ^ 9 - 3 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3;
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 6 * (u : K) ^ 3 + 8 * (u : K) + 9 * (u : K)⁻¹ + 8 * (u : K)⁻¹ ^ 3 + 7 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 11 - 2 * (u : K) ^ 9 - 3 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 2 * (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 9 * (u : K) ^ 4 - 10 * (u : K) ^ 2 - 10 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10;
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K) ^ 7 - 3 * (u : K) ^ 5 - 6 * (u : K) ^ 3 - 8 * (u : K) - 9 * (u : K)⁻¹ - 8 * (u : K)⁻¹ ^ 3 - 7 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 10 - 3 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 9 * (u : K) ^ 4 - 10 * (u : K) ^ 2 - 10 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      -(u : K) ^ 7 - 3 * (u : K) ^ 5 - 6 * (u : K) ^ 3 - 8 * (u : K) - 9 * (u : K)⁻¹ - 8 * (u : K)⁻¹ ^ 3 - 7 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h67_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 9 - 3 * (u : K) ^ 7 - 6 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 10 * (u : K) - 10 * (u : K)⁻¹ - 9 * (u : K)⁻¹ ^ 3 - 7 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 3 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 10 * (u : K) ^ 6 + 12 * (u : K) ^ 4 + 13 * (u : K) ^ 2 + 12 + 10 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -(u : K) ^ 6 - 3 * (u : K) ^ 4 - 6 * (u : K) ^ 2 - 8 - 9 * (u : K)⁻¹ ^ 2 - 8 * (u : K)⁻¹ ^ 4 - 7 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 9 + 3 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 9 * (u : K) ^ 3 + 11 * (u : K) + 11 * (u : K)⁻¹ + 9 * (u : K)⁻¹ ^ 3 + 7 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h67_wq_10 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h34_w1_2 : (rep u (wS * wT ^ (-5 : ℤ))).1 =
    !![0,
      -(u : K) ^ 5;
      (u : K)⁻¹ ^ 5,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_1 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_3 : (rep u (wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 5,
      0;
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_4 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![-(u : K)⁻¹,
      (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 1;
      -(u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_3 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_5 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![(u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 1,
      (u : K)⁻¹;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_6 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 11 * (u : K) ^ 3 + 13 * (u : K) + 13 * (u : K)⁻¹ + 12 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_5 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_7 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      -(u : K) ^ 13 - (u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3;
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 11 * (u : K) ^ 3 + 13 * (u : K) + 13 * (u : K)⁻¹ + 12 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 4 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w1_8 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2,
      (u : K) ^ 13 + 2 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 5 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 13 * (u : K) ^ 3 + 13 * (u : K) + 12 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 7 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 3 * (u : K) ^ 10 + 7 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 16 * (u : K) ^ 4 + 20 * (u : K) ^ 2 + 21 + 21 * (u : K)⁻¹ ^ 2 + 19 * (u : K)⁻¹ ^ 4 + 15 * (u : K)⁻¹ ^ 6 + 10 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w1_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h34_w2_2 : (rep u (wS * wT ^ (-6 : ℤ))).1 =
    !![0,
      -(u : K) ^ 6;
      (u : K)⁻¹ ^ 6,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_1 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_3 : (rep u (wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 6,
      0;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_4 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![-(u : K) ^ 8,
      -(u : K) ^ 7 - (u : K) ^ 5;
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_3 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_5 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7 - (u : K) ^ 5,
      (u : K) ^ 8;
      -(u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_6 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![-(u : K) - (u : K)⁻¹,
      (u : K) ^ 14 + (u : K) ^ 12 + 2 * (u : K) ^ 10 + 2 * (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1;
      -1 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      (u : K) ^ 13 + 2 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 8 * (u : K) ^ 5 + 10 * (u : K) ^ 3 + 11 * (u : K) + 11 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_5 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_7 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![(u : K) ^ 14 + (u : K) ^ 12 + 2 * (u : K) ^ 10 + 2 * (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1,
      (u : K) + (u : K)⁻¹;
      (u : K) ^ 13 + 2 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 8 * (u : K) ^ 5 + 10 * (u : K) ^ 3 + 11 * (u : K) + 11 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 6 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      1 + 2 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_8 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-2 : ℤ))).1 =
    !![(u : K) ^ 12 + (u : K) ^ 10 + 2 * (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹;
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 8 * (u : K) ^ 3 + 10 * (u : K) + 11 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 14 - 3 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 10 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 18 * (u : K) ^ 4 - 20 * (u : K) ^ 2 - 20 - 19 * (u : K)⁻¹ ^ 2 - 16 * (u : K)⁻¹ ^ 4 - 12 * (u : K)⁻¹ ^ 6 - 8 * (u : K)⁻¹ ^ 8 - 5 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_7 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_9 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 4 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 2 * (u : K) - (u : K)⁻¹,
      -(u : K) ^ 12 - (u : K) ^ 10 - 2 * (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - (u : K)⁻¹ ^ 2;
      -(u : K) ^ 14 - 3 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 10 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 18 * (u : K) ^ 4 - 20 * (u : K) ^ 2 - 20 - 19 * (u : K)⁻¹ ^ 2 - 16 * (u : K)⁻¹ ^ 4 - 12 * (u : K)⁻¹ ^ 6 - 8 * (u : K)⁻¹ ^ 8 - 5 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      -(u : K) ^ 11 - 2 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 6 * (u : K) ^ 5 - 8 * (u : K) ^ 3 - 10 * (u : K) - 11 * (u : K)⁻¹ - 11 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 6 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - 2 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_10 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 12 - (u : K) ^ 10 - 2 * (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - (u : K)⁻¹ ^ 2,
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹;
      -(u : K) ^ 11 - 2 * (u : K) ^ 9 - 4 * (u : K) ^ 7 - 6 * (u : K) ^ 5 - 8 * (u : K) ^ 3 - 10 * (u : K) - 11 * (u : K)⁻¹ - 11 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 6 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - 2 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 10 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 18 * (u : K) ^ 4 + 20 * (u : K) ^ 2 + 20 + 19 * (u : K)⁻¹ ^ 2 + 16 * (u : K)⁻¹ ^ 4 + 12 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 5 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_w2_11 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wS * wS)).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹,
      (u : K) ^ 12 + (u : K) ^ 10 + 2 * (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2;
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 10 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 18 * (u : K) ^ 4 + 20 * (u : K) ^ 2 + 20 + 19 * (u : K)⁻¹ ^ 2 + 16 * (u : K)⁻¹ ^ 4 + 12 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 5 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 8 * (u : K) ^ 3 + 10 * (u : K) + 11 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 6 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_w2_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h34_wp_2 : (rep u (wS * wT ^ (-2 : ℤ))).1 =
    !![0,
      -(u : K) ^ 2;
      (u : K)⁻¹ ^ 2,
      -(u : K) - (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_1 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_3 : (rep u (wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 2,
      0;
      -(u : K) - (u : K)⁻¹,
      -(u : K)⁻¹ ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_4 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ))).1 =
    !![-(u : K) ^ 7,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2;
      -(u : K) ^ 6 - (u : K) ^ 4,
      -(u : K) ^ 5 - 2 * (u : K) ^ 3 - 2 * (u : K) - 2 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_3 u hd, rT_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_5 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2,
      (u : K) ^ 7;
      -(u : K) ^ 5 - 2 * (u : K) ^ 3 - 2 * (u : K) - 2 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      (u : K) ^ 6 + (u : K) ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_6 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![-(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      (u : K) ^ 11 + (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      -(u : K) - 2 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 8 + 7 * (u : K)⁻¹ ^ 2 + 6 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_5 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_7 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 8 + 7 * (u : K)⁻¹ ^ 2 + 6 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) + 2 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_8 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![(u : K) ^ 5 + (u : K) ^ 3 + 2 * (u : K) + 3 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 4 * (u : K) ^ 12 - 7 * (u : K) ^ 10 - 10 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 16 * (u : K) ^ 4 - 17 * (u : K) ^ 2 - 16 - 14 * (u : K)⁻¹ ^ 2 - 10 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10;
      (u : K) ^ 4 + 2 * (u : K) ^ 2 + 3 + 5 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 8 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 11 * (u : K) ^ 9 - 17 * (u : K) ^ 7 - 24 * (u : K) ^ 5 - 30 * (u : K) ^ 3 - 34 * (u : K) - 35 * (u : K)⁻¹ - 33 * (u : K)⁻¹ ^ 3 - 27 * (u : K)⁻¹ ^ 5 - 20 * (u : K)⁻¹ ^ 7 - 13 * (u : K)⁻¹ ^ 9 - 7 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_7 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_9 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 16 - 2 * (u : K) ^ 14 - 4 * (u : K) ^ 12 - 7 * (u : K) ^ 10 - 10 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 16 * (u : K) ^ 4 - 17 * (u : K) ^ 2 - 16 - 14 * (u : K)⁻¹ ^ 2 - 10 * (u : K)⁻¹ ^ 4 - 6 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      -(u : K) ^ 5 - (u : K) ^ 3 - 2 * (u : K) - 3 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 4 * (u : K)⁻¹ ^ 5 - 3 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11;
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 11 * (u : K) ^ 9 - 17 * (u : K) ^ 7 - 24 * (u : K) ^ 5 - 30 * (u : K) ^ 3 - 34 * (u : K) - 35 * (u : K)⁻¹ - 33 * (u : K)⁻¹ ^ 3 - 27 * (u : K)⁻¹ ^ 5 - 20 * (u : K)⁻¹ ^ 7 - 13 * (u : K)⁻¹ ^ 9 - 7 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      -(u : K) ^ 4 - 2 * (u : K) ^ 2 - 3 - 5 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 8 * (u : K)⁻¹ ^ 6 - 7 * (u : K)⁻¹ ^ 8 - 6 * (u : K)⁻¹ ^ 10 - 4 * (u : K)⁻¹ ^ 12 - 2 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_10 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![-(u : K) ^ 18 - 2 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 7 * (u : K) ^ 12 - 10 * (u : K) ^ 10 - 14 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 17 * (u : K) ^ 4 - 16 * (u : K) ^ 2 - 14 - 10 * (u : K)⁻¹ ^ 2 - 6 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 11 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 24 * (u : K) ^ 7 - 30 * (u : K) ^ 5 - 34 * (u : K) ^ 3 - 34 * (u : K) - 32 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 20 * (u : K)⁻¹ ^ 5 - 13 * (u : K)⁻¹ ^ 7 - 7 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 11 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 24 * (u : K) ^ 7 - 30 * (u : K) ^ 5 - 34 * (u : K) ^ 3 - 35 * (u : K) - 33 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 20 * (u : K)⁻¹ ^ 5 - 13 * (u : K)⁻¹ ^ 7 - 7 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 17 * (u : K) ^ 10 - 28 * (u : K) ^ 8 - 41 * (u : K) ^ 6 - 54 * (u : K) ^ 4 - 65 * (u : K) ^ 2 - 71 - 71 * (u : K)⁻¹ ^ 2 - 65 * (u : K)⁻¹ ^ 4 - 54 * (u : K)⁻¹ ^ 6 - 41 * (u : K)⁻¹ ^ 8 - 27 * (u : K)⁻¹ ^ 10 - 16 * (u : K)⁻¹ ^ 12 - 8 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_9 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wp_11 : (rep u (wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 11 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 24 * (u : K) ^ 7 - 30 * (u : K) ^ 5 - 34 * (u : K) ^ 3 - 34 * (u : K) - 32 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 20 * (u : K)⁻¹ ^ 5 - 13 * (u : K)⁻¹ ^ 7 - 7 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 18 + 2 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 7 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 16 * (u : K) ^ 2 + 14 + 10 * (u : K)⁻¹ ^ 2 + 6 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8;
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 17 * (u : K) ^ 10 - 28 * (u : K) ^ 8 - 41 * (u : K) ^ 6 - 54 * (u : K) ^ 4 - 65 * (u : K) ^ 2 - 71 - 71 * (u : K)⁻¹ ^ 2 - 65 * (u : K)⁻¹ ^ 4 - 54 * (u : K)⁻¹ ^ 6 - 41 * (u : K)⁻¹ ^ 8 - 27 * (u : K)⁻¹ ^ 10 - 16 * (u : K)⁻¹ ^ 12 - 8 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 3 * (u : K) ^ 15 + 6 * (u : K) ^ 13 + 11 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 24 * (u : K) ^ 7 + 30 * (u : K) ^ 5 + 34 * (u : K) ^ 3 + 35 * (u : K) + 33 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 20 * (u : K)⁻¹ ^ 5 + 13 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 3 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h34_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 5,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4;
      (u : K)⁻¹ ^ 6,
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_2 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K)⁻¹ ^ 5;
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![-1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9;
      -(u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 5 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_4 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 5 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 5 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 4 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 10 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 19 * (u : K) ^ 2 + 19 + 17 * (u : K)⁻¹ ^ 2 + 15 * (u : K)⁻¹ ^ 4 + 11 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 10 * (u : K) ^ 5 + 13 * (u : K) ^ 3 + 16 * (u : K) + 17 * (u : K)⁻¹ + 16 * (u : K)⁻¹ ^ 3 + 14 * (u : K)⁻¹ ^ 5 + 11 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_6 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![(u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 10 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 19 * (u : K) ^ 2 + 19 + 17 * (u : K)⁻¹ ^ 2 + 15 * (u : K)⁻¹ ^ 4 + 11 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 5 * (u : K) ^ 5 - 5 * (u : K) ^ 3 - 4 * (u : K) - 3 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 10 * (u : K) ^ 5 + 13 * (u : K) ^ 3 + 16 * (u : K) + 17 * (u : K)⁻¹ + 16 * (u : K)⁻¹ ^ 3 + 14 * (u : K)⁻¹ ^ 5 + 11 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 4 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ))).1 =
    !![(u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 19 * (u : K) ^ 7 + 19 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 15 * (u : K) + 11 * (u : K)⁻¹ + 7 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 20 * (u : K) ^ 12 + 33 * (u : K) ^ 10 + 48 * (u : K) ^ 8 + 63 * (u : K) ^ 6 + 75 * (u : K) ^ 4 + 81 * (u : K) ^ 2 + 82 + 76 * (u : K)⁻¹ ^ 2 + 65 * (u : K)⁻¹ ^ 4 + 51 * (u : K)⁻¹ ^ 6 + 37 * (u : K)⁻¹ ^ 8 + 24 * (u : K)⁻¹ ^ 10 + 14 * (u : K)⁻¹ ^ 12 + 7 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18;
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 13 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 16 * (u : K) ^ 2 + 14 + 11 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 10 * (u : K) ^ 11 + 20 * (u : K) ^ 9 + 32 * (u : K) ^ 7 + 46 * (u : K) ^ 5 + 59 * (u : K) ^ 3 + 68 * (u : K) + 72 * (u : K)⁻¹ + 69 * (u : K)⁻¹ ^ 3 + 61 * (u : K)⁻¹ ^ 5 + 49 * (u : K)⁻¹ ^ 7 + 36 * (u : K)⁻¹ ^ 9 + 24 * (u : K)⁻¹ ^ 11 + 14 * (u : K)⁻¹ ^ 13 + 7 * (u : K)⁻¹ ^ 15 + 3 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_8 u hd, rT_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ) * wS)).1 =
    !![(u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 20 * (u : K) ^ 12 + 33 * (u : K) ^ 10 + 48 * (u : K) ^ 8 + 63 * (u : K) ^ 6 + 75 * (u : K) ^ 4 + 81 * (u : K) ^ 2 + 82 + 76 * (u : K)⁻¹ ^ 2 + 65 * (u : K)⁻¹ ^ 4 + 51 * (u : K)⁻¹ ^ 6 + 37 * (u : K)⁻¹ ^ 8 + 24 * (u : K)⁻¹ ^ 10 + 14 * (u : K)⁻¹ ^ 12 + 7 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 19 * (u : K) ^ 7 - 19 * (u : K) ^ 5 - 17 * (u : K) ^ 3 - 15 * (u : K) - 11 * (u : K)⁻¹ - 7 * (u : K)⁻¹ ^ 3 - 4 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9;
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 10 * (u : K) ^ 11 + 20 * (u : K) ^ 9 + 32 * (u : K) ^ 7 + 46 * (u : K) ^ 5 + 59 * (u : K) ^ 3 + 68 * (u : K) + 72 * (u : K)⁻¹ + 69 * (u : K)⁻¹ ^ 3 + 61 * (u : K)⁻¹ ^ 5 + 49 * (u : K)⁻¹ ^ 7 + 36 * (u : K)⁻¹ ^ 9 + 24 * (u : K)⁻¹ ^ 11 + 14 * (u : K)⁻¹ ^ 13 + 7 * (u : K)⁻¹ ^ 15 + 3 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19,
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 6 * (u : K) ^ 12 - 10 * (u : K) ^ 10 - 13 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 17 * (u : K) ^ 4 - 16 * (u : K) ^ 2 - 14 - 11 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 19 * (u : K) ^ 7 - 19 * (u : K) ^ 5 - 17 * (u : K) ^ 3 - 15 * (u : K) - 11 * (u : K)⁻¹ - 7 * (u : K)⁻¹ ^ 3 - 4 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9,
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 20 * (u : K) ^ 12 - 33 * (u : K) ^ 10 - 48 * (u : K) ^ 8 - 63 * (u : K) ^ 6 - 75 * (u : K) ^ 4 - 81 * (u : K) ^ 2 - 82 - 76 * (u : K)⁻¹ ^ 2 - 65 * (u : K)⁻¹ ^ 4 - 51 * (u : K)⁻¹ ^ 6 - 37 * (u : K)⁻¹ ^ 8 - 24 * (u : K)⁻¹ ^ 10 - 14 * (u : K)⁻¹ ^ 12 - 7 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18;
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 6 * (u : K) ^ 12 - 10 * (u : K) ^ 10 - 13 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 17 * (u : K) ^ 4 - 16 * (u : K) ^ 2 - 14 - 11 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 4 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 10 * (u : K) ^ 11 - 20 * (u : K) ^ 9 - 32 * (u : K) ^ 7 - 46 * (u : K) ^ 5 - 59 * (u : K) ^ 3 - 68 * (u : K) - 72 * (u : K)⁻¹ - 69 * (u : K)⁻¹ ^ 3 - 61 * (u : K)⁻¹ ^ 5 - 49 * (u : K)⁻¹ ^ 7 - 36 * (u : K)⁻¹ ^ 9 - 24 * (u : K)⁻¹ ^ 11 - 14 * (u : K)⁻¹ ^ 13 - 7 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 20 * (u : K) ^ 12 - 33 * (u : K) ^ 10 - 48 * (u : K) ^ 8 - 63 * (u : K) ^ 6 - 75 * (u : K) ^ 4 - 81 * (u : K) ^ 2 - 82 - 76 * (u : K)⁻¹ ^ 2 - 65 * (u : K)⁻¹ ^ 4 - 51 * (u : K)⁻¹ ^ 6 - 37 * (u : K)⁻¹ ^ 8 - 24 * (u : K)⁻¹ ^ 10 - 14 * (u : K)⁻¹ ^ 12 - 7 * (u : K)⁻¹ ^ 14 - 3 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 19 * (u : K) ^ 7 + 19 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 15 * (u : K) + 11 * (u : K)⁻¹ + 7 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9;
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 10 * (u : K) ^ 11 - 20 * (u : K) ^ 9 - 32 * (u : K) ^ 7 - 46 * (u : K) ^ 5 - 59 * (u : K) ^ 3 - 68 * (u : K) - 72 * (u : K)⁻¹ - 69 * (u : K)⁻¹ ^ 3 - 61 * (u : K)⁻¹ ^ 5 - 49 * (u : K)⁻¹ ^ 7 - 36 * (u : K)⁻¹ ^ 9 - 24 * (u : K)⁻¹ ^ 11 - 14 * (u : K)⁻¹ ^ 13 - 7 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 16 + 3 * (u : K) ^ 14 + 6 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 13 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 16 * (u : K) ^ 2 + 14 + 11 * (u : K)⁻¹ ^ 2 + 7 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h34_wq_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 17 - 4 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 20 * (u : K) ^ 11 - 33 * (u : K) ^ 9 - 48 * (u : K) ^ 7 - 63 * (u : K) ^ 5 - 75 * (u : K) ^ 3 - 81 * (u : K) - 82 * (u : K)⁻¹ - 76 * (u : K)⁻¹ ^ 3 - 65 * (u : K)⁻¹ ^ 5 - 51 * (u : K)⁻¹ ^ 7 - 37 * (u : K)⁻¹ ^ 9 - 24 * (u : K)⁻¹ ^ 11 - 14 * (u : K)⁻¹ ^ 13 - 7 * (u : K)⁻¹ ^ 15 - 3 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 20 + 4 * (u : K) ^ 18 + 10 * (u : K) ^ 16 + 20 * (u : K) ^ 14 + 34 * (u : K) ^ 12 + 50 * (u : K) ^ 10 + 67 * (u : K) ^ 8 + 82 * (u : K) ^ 6 + 92 * (u : K) ^ 4 + 96 * (u : K) ^ 2 + 93 + 83 * (u : K)⁻¹ ^ 2 + 69 * (u : K)⁻¹ ^ 4 + 53 * (u : K)⁻¹ ^ 6 + 38 * (u : K)⁻¹ ^ 8 + 24 * (u : K)⁻¹ ^ 10 + 14 * (u : K)⁻¹ ^ 12 + 7 * (u : K)⁻¹ ^ 14 + 3 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18;
      -(u : K) ^ 14 - 4 * (u : K) ^ 12 - 10 * (u : K) ^ 10 - 20 * (u : K) ^ 8 - 32 * (u : K) ^ 6 - 46 * (u : K) ^ 4 - 59 * (u : K) ^ 2 - 68 - 72 * (u : K)⁻¹ ^ 2 - 69 * (u : K)⁻¹ ^ 4 - 61 * (u : K)⁻¹ ^ 6 - 49 * (u : K)⁻¹ ^ 8 - 36 * (u : K)⁻¹ ^ 10 - 24 * (u : K)⁻¹ ^ 12 - 14 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 20 * (u : K) ^ 11 + 33 * (u : K) ^ 9 + 48 * (u : K) ^ 7 + 63 * (u : K) ^ 5 + 75 * (u : K) ^ 3 + 82 * (u : K) + 83 * (u : K)⁻¹ + 76 * (u : K)⁻¹ ^ 3 + 65 * (u : K)⁻¹ ^ 5 + 51 * (u : K)⁻¹ ^ 7 + 37 * (u : K)⁻¹ ^ 9 + 24 * (u : K)⁻¹ ^ 11 + 14 * (u : K)⁻¹ ^ 13 + 7 * (u : K)⁻¹ ^ 15 + 3 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h34_wq_12 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h89_w1_2 : (rep u (wS * wT ^ (-5 : ℤ))).1 =
    !![0,
      -(u : K) ^ 5;
      (u : K)⁻¹ ^ 5,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_1 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_3 : (rep u (wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 5,
      0;
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_4 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![-(u : K)⁻¹ ^ 3,
      (u : K) ^ 12 + (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2;
      -(u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 5 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_3 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_5 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2,
      (u : K)⁻¹ ^ 3;
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 5 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_6 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![(u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      -(u : K) ^ 14 - 2 * (u : K) ^ 12 - 3 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4;
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 5 * (u : K)⁻¹ ^ 2 + 5 * (u : K)⁻¹ ^ 4 + 5 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      -(u : K) ^ 13 - 3 * (u : K) ^ 11 - 6 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 13 * (u : K) ^ 3 - 14 * (u : K) - 14 * (u : K)⁻¹ - 13 * (u : K)⁻¹ ^ 3 - 11 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 5 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_5 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_7 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![-(u : K) ^ 14 - 2 * (u : K) ^ 12 - 3 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4,
      -(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      -(u : K) ^ 13 - 3 * (u : K) ^ 11 - 6 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 13 * (u : K) ^ 3 - 14 * (u : K) - 14 * (u : K)⁻¹ - 13 * (u : K)⁻¹ ^ 3 - 11 * (u : K)⁻¹ ^ 5 - 8 * (u : K)⁻¹ ^ 7 - 5 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 5 * (u : K)⁻¹ ^ 2 - 5 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_8 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4;
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 5 * (u : K)⁻¹ ^ 2 - 5 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - 2 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 13 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 13 * (u : K)⁻¹ ^ 3 + 11 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 5 * (u : K)⁻¹ ^ 9 + 3 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_9 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS)).1 =
    !![(u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 11 * (u : K) ^ 5 + 13 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 13 * (u : K)⁻¹ ^ 3 + 11 * (u : K)⁻¹ ^ 5 + 8 * (u : K)⁻¹ ^ 7 + 5 * (u : K)⁻¹ ^ 9 + 3 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 5 * (u : K)⁻¹ ^ 2 + 5 * (u : K)⁻¹ ^ 4 + 5 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w1_10 : (rep u (wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS * wT ^ (1 : ℤ))).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 11 * (u : K) ^ 6 + 13 * (u : K) ^ 4 + 14 * (u : K) ^ 2 + 14 + 13 * (u : K)⁻¹ ^ 2 + 11 * (u : K)⁻¹ ^ 4 + 8 * (u : K)⁻¹ ^ 6 + 5 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 18 * (u : K) + 18 * (u : K)⁻¹ + 18 * (u : K)⁻¹ ^ 3 + 16 * (u : K)⁻¹ ^ 5 + 13 * (u : K)⁻¹ ^ 7 + 9 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w1_9 u hd, rT_1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h89_w2_2 : (rep u (wS * wT ^ (-7 : ℤ))).1 =
    !![0,
      -(u : K) ^ 7;
      (u : K)⁻¹ ^ 7,
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_1 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_3 : (rep u (wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7,
      0;
      -(u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_4 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![-1,
      (u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K);
      -(u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 6 + 6 * (u : K)⁻¹ ^ 2 + 5 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_3 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_5 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![(u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K),
      1;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 6 + 6 * (u : K)⁻¹ ^ 2 + 5 * (u : K)⁻¹ ^ 4 + 4 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_6 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 16 + (u : K) ^ 14 + (u : K) ^ 12 + (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4,
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 6 * (u : K) ^ 3 + 6 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 15 * (u : K) ^ 4 + 17 * (u : K) ^ 2 + 18 + 17 * (u : K)⁻¹ ^ 2 + 16 * (u : K)⁻¹ ^ 4 + 13 * (u : K)⁻¹ ^ 6 + 10 * (u : K)⁻¹ ^ 8 + 7 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_5 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_7 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 16 - (u : K) ^ 14 - (u : K) ^ 12 - (u : K) ^ 10 - (u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4;
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 15 * (u : K) ^ 4 + 17 * (u : K) ^ 2 + 18 + 17 * (u : K)⁻¹ ^ 2 + 16 * (u : K)⁻¹ ^ 4 + 13 * (u : K)⁻¹ ^ 6 + 10 * (u : K)⁻¹ ^ 8 + 7 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 6 * (u : K) ^ 5 - 6 * (u : K) ^ 3 - 6 * (u : K) - 5 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 3 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_w2_8 : (rep u (wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (1 : ℤ))).1 =
    !![(u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2,
      (u : K) ^ 13 + 2 * (u : K) ^ 11 + 2 * (u : K) ^ 9 + 2 * (u : K) ^ 7 + 2 * (u : K) ^ 5 + 2 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 12 * (u : K) ^ 7 + 15 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 18 * (u : K) + 17 * (u : K)⁻¹ + 16 * (u : K)⁻¹ ^ 3 + 13 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K) ^ 12 + 3 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 9 * (u : K) ^ 4 + 11 * (u : K) ^ 2 + 12 + 12 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_w2_7 u hd, rT_1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h89_wp_2 : (rep u (wS * wT ^ (-4 : ℤ))).1 =
    !![0,
      -(u : K) ^ 4;
      (u : K)⁻¹ ^ 4,
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_1 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_3 : (rep u (wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![-(u : K) ^ 4,
      0;
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_4 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![-(u : K)⁻¹ ^ 4,
      (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      -(u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_3 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_5 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K)⁻¹ ^ 4;
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_6 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![(u : K) ^ 17 + (u : K) ^ 15 + (u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 13 * (u : K) ^ 7 + 17 * (u : K) ^ 5 + 20 * (u : K) ^ 3 + 22 * (u : K) + 22 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_5 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_7 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![(u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 17 - (u : K) ^ 15 - (u : K) ^ 13 - (u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3;
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 13 * (u : K) ^ 7 + 17 * (u : K) ^ 5 + 20 * (u : K) ^ 3 + 22 * (u : K) + 22 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 3 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_8 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 20 + 2 * (u : K) ^ 18 + 3 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 20 * (u : K) + 17 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13;
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 21 * (u : K) + 18 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 18 * (u : K) ^ 12 + 29 * (u : K) ^ 10 + 42 * (u : K) ^ 8 + 56 * (u : K) ^ 6 + 68 * (u : K) ^ 4 + 77 * (u : K) ^ 2 + 81 + 79 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 48 * (u : K)⁻¹ ^ 8 + 35 * (u : K)⁻¹ ^ 10 + 23 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_7 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_9 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![(u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 20 * (u : K) + 17 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 20 - 2 * (u : K) ^ 18 - 3 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 18 * (u : K) ^ 12 + 29 * (u : K) ^ 10 + 42 * (u : K) ^ 8 + 56 * (u : K) ^ 6 + 68 * (u : K) ^ 4 + 77 * (u : K) ^ 2 + 81 + 79 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 48 * (u : K)⁻¹ ^ 8 + 35 * (u : K)⁻¹ ^ 10 + 23 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 21 * (u : K) - 18 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_10 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 20 - 2 * (u : K) ^ 18 - 3 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 20 * (u : K) - 17 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 21 * (u : K) - 18 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 18 * (u : K) ^ 12 - 29 * (u : K) ^ 10 - 42 * (u : K) ^ 8 - 56 * (u : K) ^ 6 - 68 * (u : K) ^ 4 - 77 * (u : K) ^ 2 - 81 - 79 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 61 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 35 * (u : K)⁻¹ ^ 10 - 23 * (u : K)⁻¹ ^ 12 - 14 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wp_11 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 20 * (u : K) - 17 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 20 + 2 * (u : K) ^ 18 + 3 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 18 * (u : K) ^ 12 - 29 * (u : K) ^ 10 - 42 * (u : K) ^ 8 - 56 * (u : K) ^ 6 - 68 * (u : K) ^ 4 - 77 * (u : K) ^ 2 - 81 - 79 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 61 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 35 * (u : K)⁻¹ ^ 10 - 23 * (u : K)⁻¹ ^ 12 - 14 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 21 * (u : K) + 18 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h89_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 7,
      -(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K)⁻¹ ^ 8,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_2 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![-(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_4 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 5 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 15 * (u : K) ^ 2 + 15 + 14 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 12 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_6 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 15 * (u : K) ^ 2 + 15 + 14 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 5 * (u : K) ^ 5 - 5 * (u : K) ^ 3 - 4 * (u : K) - 4 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 12 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 4 - 4 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ))).1 =
    !![(u : K) ^ 21 + 3 * (u : K) ^ 19 + 6 * (u : K) ^ 17 + 9 * (u : K) ^ 15 + 12 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 10 * (u : K) + 7 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 20 + 4 * (u : K) ^ 18 + 10 * (u : K) ^ 16 + 19 * (u : K) ^ 14 + 31 * (u : K) ^ 12 + 45 * (u : K) ^ 10 + 59 * (u : K) ^ 8 + 72 * (u : K) ^ 6 + 82 * (u : K) ^ 4 + 87 * (u : K) ^ 2 + 87 + 82 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 60 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20;
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 9 * (u : K) ^ 12 + 12 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 10 + 7 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 19 * (u : K) ^ 11 + 31 * (u : K) ^ 9 + 45 * (u : K) ^ 7 + 58 * (u : K) ^ 5 + 70 * (u : K) ^ 3 + 78 * (u : K) + 81 * (u : K)⁻¹ + 78 * (u : K)⁻¹ ^ 3 + 70 * (u : K)⁻¹ ^ 5 + 59 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_8 u hd, rT_7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS)).1 =
    !![(u : K) ^ 20 + 4 * (u : K) ^ 18 + 10 * (u : K) ^ 16 + 19 * (u : K) ^ 14 + 31 * (u : K) ^ 12 + 45 * (u : K) ^ 10 + 59 * (u : K) ^ 8 + 72 * (u : K) ^ 6 + 82 * (u : K) ^ 4 + 87 * (u : K) ^ 2 + 87 + 82 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 60 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 21 - 3 * (u : K) ^ 19 - 6 * (u : K) ^ 17 - 9 * (u : K) ^ 15 - 12 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 14 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 10 * (u : K) - 7 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 19 * (u : K) ^ 11 + 31 * (u : K) ^ 9 + 45 * (u : K) ^ 7 + 58 * (u : K) ^ 5 + 70 * (u : K) ^ 3 + 78 * (u : K) + 81 * (u : K)⁻¹ + 78 * (u : K)⁻¹ ^ 3 + 70 * (u : K)⁻¹ ^ 5 + 59 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21,
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 12 * (u : K) ^ 10 - 14 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 14 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 10 - 7 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 21 - 3 * (u : K) ^ 19 - 6 * (u : K) ^ 17 - 9 * (u : K) ^ 15 - 12 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 14 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 10 * (u : K) - 7 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K) ^ 20 - 4 * (u : K) ^ 18 - 10 * (u : K) ^ 16 - 19 * (u : K) ^ 14 - 31 * (u : K) ^ 12 - 45 * (u : K) ^ 10 - 59 * (u : K) ^ 8 - 72 * (u : K) ^ 6 - 82 * (u : K) ^ 4 - 87 * (u : K) ^ 2 - 87 - 82 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 60 * (u : K)⁻¹ ^ 6 - 46 * (u : K)⁻¹ ^ 8 - 33 * (u : K)⁻¹ ^ 10 - 22 * (u : K)⁻¹ ^ 12 - 13 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20;
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 12 * (u : K) ^ 10 - 14 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 14 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 10 - 7 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      -(u : K) ^ 17 - 4 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 19 * (u : K) ^ 11 - 31 * (u : K) ^ 9 - 45 * (u : K) ^ 7 - 58 * (u : K) ^ 5 - 70 * (u : K) ^ 3 - 78 * (u : K) - 81 * (u : K)⁻¹ - 78 * (u : K)⁻¹ ^ 3 - 70 * (u : K)⁻¹ ^ 5 - 59 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 20 - 4 * (u : K) ^ 18 - 10 * (u : K) ^ 16 - 19 * (u : K) ^ 14 - 31 * (u : K) ^ 12 - 45 * (u : K) ^ 10 - 59 * (u : K) ^ 8 - 72 * (u : K) ^ 6 - 82 * (u : K) ^ 4 - 87 * (u : K) ^ 2 - 87 - 82 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 60 * (u : K)⁻¹ ^ 6 - 46 * (u : K)⁻¹ ^ 8 - 33 * (u : K)⁻¹ ^ 10 - 22 * (u : K)⁻¹ ^ 12 - 13 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 21 + 3 * (u : K) ^ 19 + 6 * (u : K) ^ 17 + 9 * (u : K) ^ 15 + 12 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 10 * (u : K) + 7 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      -(u : K) ^ 17 - 4 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 19 * (u : K) ^ 11 - 31 * (u : K) ^ 9 - 45 * (u : K) ^ 7 - 58 * (u : K) ^ 5 - 70 * (u : K) ^ 3 - 78 * (u : K) - 81 * (u : K)⁻¹ - 78 * (u : K)⁻¹ ^ 3 - 70 * (u : K)⁻¹ ^ 5 - 59 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 9 * (u : K) ^ 12 + 12 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 10 + 7 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89_wq_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 19 - 4 * (u : K) ^ 17 - 10 * (u : K) ^ 15 - 19 * (u : K) ^ 13 - 31 * (u : K) ^ 11 - 45 * (u : K) ^ 9 - 59 * (u : K) ^ 7 - 72 * (u : K) ^ 5 - 82 * (u : K) ^ 3 - 87 * (u : K) - 87 * (u : K)⁻¹ - 82 * (u : K)⁻¹ ^ 3 - 72 * (u : K)⁻¹ ^ 5 - 60 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 22 + 4 * (u : K) ^ 20 + 10 * (u : K) ^ 18 + 19 * (u : K) ^ 16 + 31 * (u : K) ^ 14 + 45 * (u : K) ^ 12 + 60 * (u : K) ^ 10 + 74 * (u : K) ^ 8 + 86 * (u : K) ^ 6 + 94 * (u : K) ^ 4 + 97 * (u : K) ^ 2 + 94 + 86 * (u : K)⁻¹ ^ 2 + 74 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20;
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 19 * (u : K) ^ 10 - 31 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 58 * (u : K) ^ 4 - 70 * (u : K) ^ 2 - 78 - 81 * (u : K)⁻¹ ^ 2 - 78 * (u : K)⁻¹ ^ 4 - 70 * (u : K)⁻¹ ^ 6 - 59 * (u : K)⁻¹ ^ 8 - 46 * (u : K)⁻¹ ^ 10 - 33 * (u : K)⁻¹ ^ 12 - 22 * (u : K)⁻¹ ^ 14 - 13 * (u : K)⁻¹ ^ 16 - 7 * (u : K)⁻¹ ^ 18 - 3 * (u : K)⁻¹ ^ 20 - (u : K)⁻¹ ^ 22,
      (u : K) ^ 19 + 4 * (u : K) ^ 17 + 10 * (u : K) ^ 15 + 19 * (u : K) ^ 13 + 31 * (u : K) ^ 11 + 45 * (u : K) ^ 9 + 59 * (u : K) ^ 7 + 72 * (u : K) ^ 5 + 82 * (u : K) ^ 3 + 88 * (u : K) + 88 * (u : K)⁻¹ + 82 * (u : K)⁻¹ ^ 3 + 72 * (u : K)⁻¹ ^ 5 + 60 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89_wq_12 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h89b_w1_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 4,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹;
      (u : K) ^ 3,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_2 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![(u : K) ^ 3 + (u : K) + (u : K)⁻¹,
      -(u : K) ^ 4;
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      -(u : K) ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (8 : ℤ))).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8;
      (u : K) ^ 10 + (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_4 u hd, rT_8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (8 : ℤ) * wS)).1 =
    !![(u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      -(u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      -(u : K) ^ 10 - (u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w1_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (8 : ℤ) * wS * wT ^ (5 : ℤ))).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 3 * (u : K) ^ 9 + 3 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 11 * (u : K) ^ 6 + 13 * (u : K) ^ 4 + 14 * (u : K) ^ 2 + 14 + 13 * (u : K)⁻¹ ^ 2 + 11 * (u : K)⁻¹ ^ 4 + 8 * (u : K)⁻¹ ^ 6 + 5 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12;
      (u : K) ^ 14 + 2 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 6 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 18 * (u : K) + 18 * (u : K)⁻¹ + 18 * (u : K)⁻¹ ^ 3 + 16 * (u : K)⁻¹ ^ 5 + 13 * (u : K)⁻¹ ^ 7 + 9 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w1_6 u hd, rT_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h89b_w2_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 3,
      (u : K) ^ 2 + 1;
      (u : K) ^ 2,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_2 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 2 + 1,
      -(u : K) ^ 3;
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      -(u : K) ^ 10 - (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 9 - (u : K) ^ 7 - 2 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 3 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 3 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_4 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 10 - (u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      -(u : K) ^ 9 - (u : K) ^ 7 - 2 * (u : K) ^ 5 - 3 * (u : K) ^ 3 - 3 * (u : K) - 3 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 3 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9,
      -(u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![-(u : K) ^ 3 - (u : K) - 2 * (u : K)⁻¹ - 2 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 4 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 8 * (u : K) ^ 8 + 10 * (u : K) ^ 6 + 12 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 12 + 11 * (u : K)⁻¹ ^ 2 + 9 * (u : K)⁻¹ ^ 4 + 7 * (u : K)⁻¹ ^ 6 + 5 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12;
      -(u : K) ^ 2 - 1 - 2 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - 3 * (u : K)⁻¹ ^ 12 - 2 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16,
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 17 * (u : K) + 18 * (u : K)⁻¹ + 17 * (u : K)⁻¹ ^ 3 + 15 * (u : K)⁻¹ ^ 5 + 12 * (u : K)⁻¹ ^ 7 + 9 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_6 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_w2_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![(u : K) ^ 16 + 2 * (u : K) ^ 14 + 4 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 8 * (u : K) ^ 8 + 10 * (u : K) ^ 6 + 12 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 12 + 11 * (u : K)⁻¹ ^ 2 + 9 * (u : K)⁻¹ ^ 4 + 7 * (u : K)⁻¹ ^ 6 + 5 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      (u : K) ^ 3 + (u : K) + 2 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13;
      (u : K) ^ 15 + 2 * (u : K) ^ 13 + 4 * (u : K) ^ 11 + 7 * (u : K) ^ 9 + 10 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 17 * (u : K) + 18 * (u : K)⁻¹ + 17 * (u : K)⁻¹ ^ 3 + 15 * (u : K)⁻¹ ^ 5 + 12 * (u : K)⁻¹ ^ 7 + 9 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K) ^ 2 + 1 + 2 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 3 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + 2 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_w2_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h89b_wp_2 : (rep u (wS * wT ^ (-4 : ℤ))).1 =
    !![0,
      -(u : K) ^ 4;
      (u : K)⁻¹ ^ 4,
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_1 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_3 : (rep u (wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![-(u : K) ^ 4,
      0;
      -(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3,
      -(u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_4 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ))).1 =
    !![-(u : K)⁻¹ ^ 4,
      (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3;
      -(u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_3 u hd, rT_m8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_5 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      (u : K)⁻¹ ^ 4;
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_6 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ))).1 =
    !![(u : K) ^ 17 + (u : K) ^ 15 + (u : K) ^ 13 + (u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      (u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 3 * (u : K) ^ 10 + 4 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 13 * (u : K) ^ 7 + 17 * (u : K) ^ 5 + 20 * (u : K) ^ 3 + 22 * (u : K) + 22 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_5 u hd, rT_6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_7 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS)).1 =
    !![(u : K) ^ 16 + 2 * (u : K) ^ 14 + 3 * (u : K) ^ 12 + 4 * (u : K) ^ 10 + 5 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 6 * (u : K) ^ 4 + 6 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 17 - (u : K) ^ 15 - (u : K) ^ 13 - (u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3;
      (u : K) ^ 15 + 3 * (u : K) ^ 13 + 6 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 13 * (u : K) ^ 7 + 17 * (u : K) ^ 5 + 20 * (u : K) ^ 3 + 22 * (u : K) + 22 * (u : K)⁻¹ + 21 * (u : K)⁻¹ ^ 3 + 18 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 7 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + 2 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      -(u : K) ^ 16 - 2 * (u : K) ^ 14 - 3 * (u : K) ^ 12 - 3 * (u : K) ^ 10 - 4 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 4 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_8 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ))).1 =
    !![(u : K) ^ 20 + 2 * (u : K) ^ 18 + 3 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 20 * (u : K) + 17 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13;
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 21 * (u : K) + 18 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 18 * (u : K) ^ 12 + 29 * (u : K) ^ 10 + 42 * (u : K) ^ 8 + 56 * (u : K) ^ 6 + 68 * (u : K) ^ 4 + 77 * (u : K) ^ 2 + 81 + 79 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 48 * (u : K)⁻¹ ^ 8 + 35 * (u : K)⁻¹ ^ 10 + 23 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_7 u hd, rT_4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_9 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS)).1 =
    !![(u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 20 * (u : K) + 17 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 20 - 2 * (u : K) ^ 18 - 3 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 10 * (u : K) ^ 14 + 18 * (u : K) ^ 12 + 29 * (u : K) ^ 10 + 42 * (u : K) ^ 8 + 56 * (u : K) ^ 6 + 68 * (u : K) ^ 4 + 77 * (u : K) ^ 2 + 81 + 79 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 48 * (u : K)⁻¹ ^ 8 + 35 * (u : K)⁻¹ ^ 10 + 23 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 21 * (u : K) - 18 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_10 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 20 - 2 * (u : K) ^ 18 - 3 * (u : K) ^ 16 - 4 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 6 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 3 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 20 * (u : K) - 17 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 21 * (u : K) - 18 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 18 * (u : K) ^ 12 - 29 * (u : K) ^ 10 - 42 * (u : K) ^ 8 - 56 * (u : K) ^ 6 - 68 * (u : K) ^ 4 - 77 * (u : K) ^ 2 - 81 - 79 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 61 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 35 * (u : K)⁻¹ ^ 10 - 23 * (u : K)⁻¹ ^ 12 - 14 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wp_11 : (rep u (wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 19 - 3 * (u : K) ^ 17 - 6 * (u : K) ^ 15 - 9 * (u : K) ^ 13 - 13 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 20 * (u : K) ^ 7 - 22 * (u : K) ^ 5 - 22 * (u : K) ^ 3 - 20 * (u : K) - 17 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 10 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 4 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 20 + 2 * (u : K) ^ 18 + 3 * (u : K) ^ 16 + 4 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 6 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 3 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 10 * (u : K) ^ 14 - 18 * (u : K) ^ 12 - 29 * (u : K) ^ 10 - 42 * (u : K) ^ 8 - 56 * (u : K) ^ 6 - 68 * (u : K) ^ 4 - 77 * (u : K) ^ 2 - 81 - 79 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 61 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 35 * (u : K)⁻¹ ^ 10 - 23 * (u : K)⁻¹ ^ 12 - 14 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 19 + 3 * (u : K) ^ 17 + 6 * (u : K) ^ 15 + 9 * (u : K) ^ 13 + 13 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 20 * (u : K) ^ 7 + 22 * (u : K) ^ 5 + 22 * (u : K) ^ 3 + 21 * (u : K) + 18 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 10 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 4 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wp_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h89b_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 7,
      -(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      (u : K)⁻¹ ^ 8,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_2 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 8 - (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![-(u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      -1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_4 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 5 + 4 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11;
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 4 * (u : K) ^ 3 + 5 * (u : K) + 5 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 15 + 2 * (u : K) ^ 13 + 3 * (u : K) ^ 11 + 4 * (u : K) ^ 9 + 5 * (u : K) ^ 7 + 5 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 4 * (u : K) + 4 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 15 * (u : K) ^ 2 + 15 + 14 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      (u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 4 * (u : K) ^ 6 + 5 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 4 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 12 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_6 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 15 * (u : K) ^ 2 + 15 + 14 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + 2 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      -(u : K) ^ 15 - 2 * (u : K) ^ 13 - 3 * (u : K) ^ 11 - 4 * (u : K) ^ 9 - 5 * (u : K) ^ 7 - 5 * (u : K) ^ 5 - 5 * (u : K) ^ 3 - 4 * (u : K) - 4 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 9 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 14 * (u : K) + 14 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 12 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 7 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + 2 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 4 * (u : K) ^ 6 - 5 * (u : K) ^ 4 - 5 * (u : K) ^ 2 - 4 - 4 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ))).1 =
    !![(u : K) ^ 21 + 3 * (u : K) ^ 19 + 6 * (u : K) ^ 17 + 9 * (u : K) ^ 15 + 12 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 10 * (u : K) + 7 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 20 + 4 * (u : K) ^ 18 + 10 * (u : K) ^ 16 + 19 * (u : K) ^ 14 + 31 * (u : K) ^ 12 + 45 * (u : K) ^ 10 + 59 * (u : K) ^ 8 + 72 * (u : K) ^ 6 + 82 * (u : K) ^ 4 + 87 * (u : K) ^ 2 + 87 + 82 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 60 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20;
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 9 * (u : K) ^ 12 + 12 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 10 + 7 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 19 * (u : K) ^ 11 + 31 * (u : K) ^ 9 + 45 * (u : K) ^ 7 + 58 * (u : K) ^ 5 + 70 * (u : K) ^ 3 + 78 * (u : K) + 81 * (u : K)⁻¹ + 78 * (u : K)⁻¹ ^ 3 + 70 * (u : K)⁻¹ ^ 5 + 59 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_8 u hd, rT_7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS)).1 =
    !![(u : K) ^ 20 + 4 * (u : K) ^ 18 + 10 * (u : K) ^ 16 + 19 * (u : K) ^ 14 + 31 * (u : K) ^ 12 + 45 * (u : K) ^ 10 + 59 * (u : K) ^ 8 + 72 * (u : K) ^ 6 + 82 * (u : K) ^ 4 + 87 * (u : K) ^ 2 + 87 + 82 * (u : K)⁻¹ ^ 2 + 72 * (u : K)⁻¹ ^ 4 + 60 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 21 - 3 * (u : K) ^ 19 - 6 * (u : K) ^ 17 - 9 * (u : K) ^ 15 - 12 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 14 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 10 * (u : K) - 7 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7;
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 19 * (u : K) ^ 11 + 31 * (u : K) ^ 9 + 45 * (u : K) ^ 7 + 58 * (u : K) ^ 5 + 70 * (u : K) ^ 3 + 78 * (u : K) + 81 * (u : K)⁻¹ + 78 * (u : K)⁻¹ ^ 3 + 70 * (u : K)⁻¹ ^ 5 + 59 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21,
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 12 * (u : K) ^ 10 - 14 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 14 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 10 - 7 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 21 - 3 * (u : K) ^ 19 - 6 * (u : K) ^ 17 - 9 * (u : K) ^ 15 - 12 * (u : K) ^ 13 - 14 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 14 * (u : K) ^ 5 - 12 * (u : K) ^ 3 - 10 * (u : K) - 7 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 2 * (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7,
      -(u : K) ^ 20 - 4 * (u : K) ^ 18 - 10 * (u : K) ^ 16 - 19 * (u : K) ^ 14 - 31 * (u : K) ^ 12 - 45 * (u : K) ^ 10 - 59 * (u : K) ^ 8 - 72 * (u : K) ^ 6 - 82 * (u : K) ^ 4 - 87 * (u : K) ^ 2 - 87 - 82 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 60 * (u : K)⁻¹ ^ 6 - 46 * (u : K)⁻¹ ^ 8 - 33 * (u : K)⁻¹ ^ 10 - 22 * (u : K)⁻¹ ^ 12 - 13 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20;
      -(u : K) ^ 18 - 3 * (u : K) ^ 16 - 6 * (u : K) ^ 14 - 9 * (u : K) ^ 12 - 12 * (u : K) ^ 10 - 14 * (u : K) ^ 8 - 14 * (u : K) ^ 6 - 14 * (u : K) ^ 4 - 12 * (u : K) ^ 2 - 10 - 7 * (u : K)⁻¹ ^ 2 - 4 * (u : K)⁻¹ ^ 4 - 2 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      -(u : K) ^ 17 - 4 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 19 * (u : K) ^ 11 - 31 * (u : K) ^ 9 - 45 * (u : K) ^ 7 - 58 * (u : K) ^ 5 - 70 * (u : K) ^ 3 - 78 * (u : K) - 81 * (u : K)⁻¹ - 78 * (u : K)⁻¹ ^ 3 - 70 * (u : K)⁻¹ ^ 5 - 59 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS)).1 =
    !![-(u : K) ^ 20 - 4 * (u : K) ^ 18 - 10 * (u : K) ^ 16 - 19 * (u : K) ^ 14 - 31 * (u : K) ^ 12 - 45 * (u : K) ^ 10 - 59 * (u : K) ^ 8 - 72 * (u : K) ^ 6 - 82 * (u : K) ^ 4 - 87 * (u : K) ^ 2 - 87 - 82 * (u : K)⁻¹ ^ 2 - 72 * (u : K)⁻¹ ^ 4 - 60 * (u : K)⁻¹ ^ 6 - 46 * (u : K)⁻¹ ^ 8 - 33 * (u : K)⁻¹ ^ 10 - 22 * (u : K)⁻¹ ^ 12 - 13 * (u : K)⁻¹ ^ 14 - 7 * (u : K)⁻¹ ^ 16 - 3 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 21 + 3 * (u : K) ^ 19 + 6 * (u : K) ^ 17 + 9 * (u : K) ^ 15 + 12 * (u : K) ^ 13 + 14 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 15 * (u : K) ^ 7 + 14 * (u : K) ^ 5 + 12 * (u : K) ^ 3 + 10 * (u : K) + 7 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      -(u : K) ^ 17 - 4 * (u : K) ^ 15 - 10 * (u : K) ^ 13 - 19 * (u : K) ^ 11 - 31 * (u : K) ^ 9 - 45 * (u : K) ^ 7 - 58 * (u : K) ^ 5 - 70 * (u : K) ^ 3 - 78 * (u : K) - 81 * (u : K)⁻¹ - 78 * (u : K)⁻¹ ^ 3 - 70 * (u : K)⁻¹ ^ 5 - 59 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 18 + 3 * (u : K) ^ 16 + 6 * (u : K) ^ 14 + 9 * (u : K) ^ 12 + 12 * (u : K) ^ 10 + 14 * (u : K) ^ 8 + 14 * (u : K) ^ 6 + 14 * (u : K) ^ 4 + 12 * (u : K) ^ 2 + 10 + 7 * (u : K)⁻¹ ^ 2 + 4 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h89b_wq_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 19 - 4 * (u : K) ^ 17 - 10 * (u : K) ^ 15 - 19 * (u : K) ^ 13 - 31 * (u : K) ^ 11 - 45 * (u : K) ^ 9 - 59 * (u : K) ^ 7 - 72 * (u : K) ^ 5 - 82 * (u : K) ^ 3 - 87 * (u : K) - 87 * (u : K)⁻¹ - 82 * (u : K)⁻¹ ^ 3 - 72 * (u : K)⁻¹ ^ 5 - 60 * (u : K)⁻¹ ^ 7 - 46 * (u : K)⁻¹ ^ 9 - 33 * (u : K)⁻¹ ^ 11 - 22 * (u : K)⁻¹ ^ 13 - 13 * (u : K)⁻¹ ^ 15 - 7 * (u : K)⁻¹ ^ 17 - 3 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 22 + 4 * (u : K) ^ 20 + 10 * (u : K) ^ 18 + 19 * (u : K) ^ 16 + 31 * (u : K) ^ 14 + 45 * (u : K) ^ 12 + 60 * (u : K) ^ 10 + 74 * (u : K) ^ 8 + 86 * (u : K) ^ 6 + 94 * (u : K) ^ 4 + 97 * (u : K) ^ 2 + 94 + 86 * (u : K)⁻¹ ^ 2 + 74 * (u : K)⁻¹ ^ 4 + 61 * (u : K)⁻¹ ^ 6 + 46 * (u : K)⁻¹ ^ 8 + 33 * (u : K)⁻¹ ^ 10 + 22 * (u : K)⁻¹ ^ 12 + 13 * (u : K)⁻¹ ^ 14 + 7 * (u : K)⁻¹ ^ 16 + 3 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20;
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 19 * (u : K) ^ 10 - 31 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 58 * (u : K) ^ 4 - 70 * (u : K) ^ 2 - 78 - 81 * (u : K)⁻¹ ^ 2 - 78 * (u : K)⁻¹ ^ 4 - 70 * (u : K)⁻¹ ^ 6 - 59 * (u : K)⁻¹ ^ 8 - 46 * (u : K)⁻¹ ^ 10 - 33 * (u : K)⁻¹ ^ 12 - 22 * (u : K)⁻¹ ^ 14 - 13 * (u : K)⁻¹ ^ 16 - 7 * (u : K)⁻¹ ^ 18 - 3 * (u : K)⁻¹ ^ 20 - (u : K)⁻¹ ^ 22,
      (u : K) ^ 19 + 4 * (u : K) ^ 17 + 10 * (u : K) ^ 15 + 19 * (u : K) ^ 13 + 31 * (u : K) ^ 11 + 45 * (u : K) ^ 9 + 59 * (u : K) ^ 7 + 72 * (u : K) ^ 5 + 82 * (u : K) ^ 3 + 88 * (u : K) + 88 * (u : K)⁻¹ + 82 * (u : K)⁻¹ ^ 3 + 72 * (u : K)⁻¹ ^ 5 + 60 * (u : K)⁻¹ ^ 7 + 46 * (u : K)⁻¹ ^ 9 + 33 * (u : K)⁻¹ ^ 11 + 22 * (u : K)⁻¹ ^ 13 + 13 * (u : K)⁻¹ ^ 15 + 7 * (u : K)⁻¹ ^ 17 + 3 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h89b_wq_12 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h59_w1_2 : (rep u (wS * wT ^ (-6 : ℤ))).1 =
    !![0,
      -(u : K) ^ 6;
      (u : K)⁻¹ ^ 6,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_1 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_3 : (rep u (wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 6,
      0;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_4 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 3,
      (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4;
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_3 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_5 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4,
      (u : K) ^ 3;
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_6 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ))).1 =
    !![(u : K) ^ 4 + (u : K) ^ 2 + 1,
      -(u : K) ^ 11 - 2 * (u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 2 * (u : K) ^ 3 - (u : K);
      (u : K) ^ 3 + 2 * (u : K) + 3 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 10 * (u : K) ^ 2 - 10 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_5 u hd, rT_m4 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_7 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS)).1 =
    !![-(u : K) ^ 11 - 2 * (u : K) ^ 9 - 2 * (u : K) ^ 7 - 3 * (u : K) ^ 5 - 2 * (u : K) ^ 3 - (u : K),
      -(u : K) ^ 4 - (u : K) ^ 2 - 1;
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 10 * (u : K) ^ 2 - 10 - 9 * (u : K)⁻¹ ^ 2 - 7 * (u : K)⁻¹ ^ 4 - 5 * (u : K)⁻¹ ^ 6 - 3 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      -(u : K) ^ 3 - 2 * (u : K) - 3 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 3 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_8 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 2 - (u : K)⁻¹ ^ 2,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 3 * (u : K) + (u : K)⁻¹;
      -(u : K) ^ 7 - 3 * (u : K) ^ 5 - 5 * (u : K) ^ 3 - 8 * (u : K) - 10 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 9 * (u : K)⁻¹ ^ 5 - 7 * (u : K)⁻¹ ^ 7 - 5 * (u : K)⁻¹ ^ 9 - 3 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13,
      (u : K) ^ 12 + 4 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 15 * (u : K) ^ 6 + 21 * (u : K) ^ 4 + 25 * (u : K) ^ 2 + 26 + 23 * (u : K)⁻¹ ^ 2 + 19 * (u : K)⁻¹ ^ 4 + 13 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_7 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_9 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 13 + 3 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 3 * (u : K) + (u : K)⁻¹,
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2;
      (u : K) ^ 12 + 4 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 15 * (u : K) ^ 6 + 21 * (u : K) ^ 4 + 25 * (u : K) ^ 2 + 26 + 23 * (u : K)⁻¹ ^ 2 + 19 * (u : K)⁻¹ ^ 4 + 13 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 4 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 8 * (u : K) + 10 * (u : K)⁻¹ + 10 * (u : K)⁻¹ ^ 3 + 9 * (u : K)⁻¹ ^ 5 + 7 * (u : K)⁻¹ ^ 7 + 5 * (u : K)⁻¹ ^ 9 + 3 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_10 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 16 + 3 * (u : K) ^ 14 + 5 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 5 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + (u : K) ^ 2,
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 14 * (u : K) ^ 9 + 17 * (u : K) ^ 7 + 18 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 11 * (u : K) + 7 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 15 * (u : K) ^ 9 + 21 * (u : K) ^ 7 + 25 * (u : K) ^ 5 + 26 * (u : K) ^ 3 + 23 * (u : K) + 19 * (u : K)⁻¹ + 13 * (u : K)⁻¹ ^ 3 + 8 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K) ^ 14 + 5 * (u : K) ^ 12 + 14 * (u : K) ^ 10 + 28 * (u : K) ^ 8 + 45 * (u : K) ^ 6 + 62 * (u : K) ^ 4 + 75 * (u : K) ^ 2 + 79 + 76 * (u : K)⁻¹ ^ 2 + 65 * (u : K)⁻¹ ^ 4 + 50 * (u : K)⁻¹ ^ 6 + 34 * (u : K)⁻¹ ^ 8 + 20 * (u : K)⁻¹ ^ 10 + 10 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_9 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_11 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 14 * (u : K) ^ 9 + 17 * (u : K) ^ 7 + 18 * (u : K) ^ 5 + 16 * (u : K) ^ 3 + 11 * (u : K) + 7 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - (u : K) ^ 2;
      (u : K) ^ 14 + 5 * (u : K) ^ 12 + 14 * (u : K) ^ 10 + 28 * (u : K) ^ 8 + 45 * (u : K) ^ 6 + 62 * (u : K) ^ 4 + 75 * (u : K) ^ 2 + 79 + 76 * (u : K)⁻¹ ^ 2 + 65 * (u : K)⁻¹ ^ 4 + 50 * (u : K)⁻¹ ^ 6 + 34 * (u : K)⁻¹ ^ 8 + 20 * (u : K)⁻¹ ^ 10 + 10 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 15 * (u : K) ^ 9 - 21 * (u : K) ^ 7 - 25 * (u : K) ^ 5 - 26 * (u : K) ^ 3 - 23 * (u : K) - 19 * (u : K)⁻¹ - 13 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_12 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 18 + 4 * (u : K) ^ 16 + 9 * (u : K) ^ 14 + 14 * (u : K) ^ 12 + 17 * (u : K) ^ 10 + 18 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 11 * (u : K) ^ 4 + 7 * (u : K) ^ 2 + 3 + (u : K)⁻¹ ^ 2,
      (u : K) ^ 17 + 5 * (u : K) ^ 15 + 13 * (u : K) ^ 13 + 24 * (u : K) ^ 11 + 35 * (u : K) ^ 9 + 43 * (u : K) ^ 7 + 45 * (u : K) ^ 5 + 40 * (u : K) ^ 3 + 31 * (u : K) + 20 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      (u : K) ^ 17 + 5 * (u : K) ^ 15 + 14 * (u : K) ^ 13 + 28 * (u : K) ^ 11 + 45 * (u : K) ^ 9 + 62 * (u : K) ^ 7 + 75 * (u : K) ^ 5 + 79 * (u : K) ^ 3 + 76 * (u : K) + 65 * (u : K)⁻¹ + 50 * (u : K)⁻¹ ^ 3 + 34 * (u : K)⁻¹ ^ 5 + 20 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 16 + 6 * (u : K) ^ 14 + 19 * (u : K) ^ 12 + 43 * (u : K) ^ 10 + 78 * (u : K) ^ 8 + 120 * (u : K) ^ 6 + 161 * (u : K) ^ 4 + 191 * (u : K) ^ 2 + 204 + 197 * (u : K)⁻¹ ^ 2 + 172 * (u : K)⁻¹ ^ 4 + 136 * (u : K)⁻¹ ^ 6 + 96 * (u : K)⁻¹ ^ 8 + 60 * (u : K)⁻¹ ^ 10 + 33 * (u : K)⁻¹ ^ 12 + 15 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_11 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_13 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 17 + 5 * (u : K) ^ 15 + 13 * (u : K) ^ 13 + 24 * (u : K) ^ 11 + 35 * (u : K) ^ 9 + 43 * (u : K) ^ 7 + 45 * (u : K) ^ 5 + 40 * (u : K) ^ 3 + 31 * (u : K) + 20 * (u : K)⁻¹ + 11 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      -(u : K) ^ 18 - 4 * (u : K) ^ 16 - 9 * (u : K) ^ 14 - 14 * (u : K) ^ 12 - 17 * (u : K) ^ 10 - 18 * (u : K) ^ 8 - 16 * (u : K) ^ 6 - 11 * (u : K) ^ 4 - 7 * (u : K) ^ 2 - 3 - (u : K)⁻¹ ^ 2;
      (u : K) ^ 16 + 6 * (u : K) ^ 14 + 19 * (u : K) ^ 12 + 43 * (u : K) ^ 10 + 78 * (u : K) ^ 8 + 120 * (u : K) ^ 6 + 161 * (u : K) ^ 4 + 191 * (u : K) ^ 2 + 204 + 197 * (u : K)⁻¹ ^ 2 + 172 * (u : K)⁻¹ ^ 4 + 136 * (u : K)⁻¹ ^ 6 + 96 * (u : K)⁻¹ ^ 8 + 60 * (u : K)⁻¹ ^ 10 + 33 * (u : K)⁻¹ ^ 12 + 15 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      -(u : K) ^ 17 - 5 * (u : K) ^ 15 - 14 * (u : K) ^ 13 - 28 * (u : K) ^ 11 - 45 * (u : K) ^ 9 - 62 * (u : K) ^ 7 - 75 * (u : K) ^ 5 - 79 * (u : K) ^ 3 - 76 * (u : K) - 65 * (u : K)⁻¹ - 50 * (u : K)⁻¹ ^ 3 - 34 * (u : K)⁻¹ ^ 5 - 20 * (u : K)⁻¹ ^ 7 - 10 * (u : K)⁻¹ ^ 9 - 4 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_12 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w1_14 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 20 + 5 * (u : K) ^ 18 + 13 * (u : K) ^ 16 + 24 * (u : K) ^ 14 + 35 * (u : K) ^ 12 + 43 * (u : K) ^ 10 + 45 * (u : K) ^ 8 + 40 * (u : K) ^ 6 + 31 * (u : K) ^ 4 + 20 * (u : K) ^ 2 + 11 + 4 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 19 + 6 * (u : K) ^ 17 + 18 * (u : K) ^ 15 + 38 * (u : K) ^ 13 + 63 * (u : K) ^ 11 + 88 * (u : K) ^ 9 + 106 * (u : K) ^ 7 + 110 * (u : K) ^ 5 + 100 * (u : K) ^ 3 + 80 * (u : K) + 55 * (u : K)⁻¹ + 32 * (u : K)⁻¹ ^ 3 + 15 * (u : K)⁻¹ ^ 5 + 5 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9;
      (u : K) ^ 19 + 6 * (u : K) ^ 17 + 19 * (u : K) ^ 15 + 43 * (u : K) ^ 13 + 78 * (u : K) ^ 11 + 120 * (u : K) ^ 9 + 161 * (u : K) ^ 7 + 191 * (u : K) ^ 5 + 204 * (u : K) ^ 3 + 197 * (u : K) + 172 * (u : K)⁻¹ + 136 * (u : K)⁻¹ ^ 3 + 96 * (u : K)⁻¹ ^ 5 + 60 * (u : K)⁻¹ ^ 7 + 33 * (u : K)⁻¹ ^ 9 + 15 * (u : K)⁻¹ ^ 11 + 5 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      (u : K) ^ 18 + 7 * (u : K) ^ 16 + 25 * (u : K) ^ 14 + 63 * (u : K) ^ 12 + 126 * (u : K) ^ 10 + 213 * (u : K) ^ 8 + 314 * (u : K) ^ 6 + 410 * (u : K) ^ 4 + 481 * (u : K) ^ 2 + 513 + 497 * (u : K)⁻¹ ^ 2 + 440 * (u : K)⁻¹ ^ 4 + 354 * (u : K)⁻¹ ^ 6 + 258 * (u : K)⁻¹ ^ 8 + 169 * (u : K)⁻¹ ^ 10 + 98 * (u : K)⁻¹ ^ 12 + 49 * (u : K)⁻¹ ^ 14 + 20 * (u : K)⁻¹ ^ 16 + 6 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w1_13 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_1 : (rep u (wS)).1 =
    !![0,
      -1;
      1,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rS1 u

theorem h59_w2_2 : (rep u (wS * wT ^ (-6 : ℤ))).1 =
    !![0,
      -(u : K) ^ 6;
      (u : K)⁻¹ ^ 6,
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_1 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_3 : (rep u (wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 6,
      0;
      -(u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_2 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_4 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 3,
      (u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4;
      -(u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_3 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_5 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4,
      (u : K) ^ 3;
      (u : K) ^ 7 + 2 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_4 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_6 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 11 + (u : K) ^ 9 + (u : K) ^ 7,
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + (u : K) ^ 2 + 1;
      (u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 3 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 2 + 2 * (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 9 + 3 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 8 * (u : K) ^ 3 + 9 * (u : K) + 9 * (u : K)⁻¹ + 8 * (u : K)⁻¹ ^ 3 + 6 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_5 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_7 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 10 + 2 * (u : K) ^ 8 + 3 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + (u : K) ^ 2 + 1,
      -(u : K) ^ 11 - (u : K) ^ 9 - (u : K) ^ 7;
      (u : K) ^ 9 + 3 * (u : K) ^ 7 + 6 * (u : K) ^ 5 + 8 * (u : K) ^ 3 + 9 * (u : K) + 9 * (u : K)⁻¹ + 8 * (u : K)⁻¹ ^ 3 + 6 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + (u : K)⁻¹ ^ 11,
      -(u : K) ^ 10 - 2 * (u : K) ^ 8 - 3 * (u : K) ^ 6 - 3 * (u : K) ^ 4 - 3 * (u : K) ^ 2 - 2 - 2 * (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_6 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_8 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ))).1 =
    !![(u : K) ^ 12 + 2 * (u : K) ^ 10 + 3 * (u : K) ^ 8 + 2 * (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2,
      (u : K) ^ 11 + 2 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹;
      (u : K) ^ 11 + 3 * (u : K) ^ 9 + 6 * (u : K) ^ 7 + 8 * (u : K) ^ 5 + 9 * (u : K) ^ 3 + 9 * (u : K) + 8 * (u : K)⁻¹ + 6 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 2 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K) ^ 10 + 3 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 11 * (u : K) ^ 4 + 14 * (u : K) ^ 2 + 15 + 15 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 9 * (u : K)⁻¹ ^ 6 + 6 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_7 u hd, rT_2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_9 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS)).1 =
    !![(u : K) ^ 11 + 2 * (u : K) ^ 9 + 4 * (u : K) ^ 7 + 4 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹,
      -(u : K) ^ 12 - 2 * (u : K) ^ 10 - 3 * (u : K) ^ 8 - 2 * (u : K) ^ 6 - (u : K) ^ 4 - (u : K) ^ 2;
      (u : K) ^ 10 + 3 * (u : K) ^ 8 + 7 * (u : K) ^ 6 + 11 * (u : K) ^ 4 + 14 * (u : K) ^ 2 + 15 + 15 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 9 * (u : K)⁻¹ ^ 6 + 6 * (u : K)⁻¹ ^ 8 + 3 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      -(u : K) ^ 11 - 3 * (u : K) ^ 9 - 6 * (u : K) ^ 7 - 8 * (u : K) ^ 5 - 9 * (u : K) ^ 3 - 9 * (u : K) - 8 * (u : K)⁻¹ - 6 * (u : K)⁻¹ ^ 3 - 4 * (u : K)⁻¹ ^ 5 - 2 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_8 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_10 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![(u : K) ^ 6 + 2 * (u : K) ^ 4 + 4 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      -(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 12 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 15 * (u : K) ^ 5 - 14 * (u : K) ^ 3 - 10 * (u : K) - 6 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      (u : K) ^ 5 + 3 * (u : K) ^ 3 + 7 * (u : K) + 11 * (u : K)⁻¹ + 14 * (u : K)⁻¹ ^ 3 + 15 * (u : K)⁻¹ ^ 5 + 15 * (u : K)⁻¹ ^ 7 + 12 * (u : K)⁻¹ ^ 9 + 9 * (u : K)⁻¹ ^ 11 + 6 * (u : K)⁻¹ ^ 13 + 3 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 19 * (u : K) ^ 10 - 31 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 58 * (u : K) ^ 4 - 68 * (u : K) ^ 2 - 71 - 67 * (u : K)⁻¹ ^ 2 - 58 * (u : K)⁻¹ ^ 4 - 45 * (u : K)⁻¹ ^ 6 - 31 * (u : K)⁻¹ ^ 8 - 19 * (u : K)⁻¹ ^ 10 - 10 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_9 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_11 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 17 - 3 * (u : K) ^ 15 - 6 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 12 * (u : K) ^ 9 - 15 * (u : K) ^ 7 - 15 * (u : K) ^ 5 - 14 * (u : K) ^ 3 - 10 * (u : K) - 6 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K) ^ 6 - 2 * (u : K) ^ 4 - 4 * (u : K) ^ 2 - 4 - 3 * (u : K)⁻¹ ^ 2 - 2 * (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6;
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 19 * (u : K) ^ 10 - 31 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 58 * (u : K) ^ 4 - 68 * (u : K) ^ 2 - 71 - 67 * (u : K)⁻¹ ^ 2 - 58 * (u : K)⁻¹ ^ 4 - 45 * (u : K)⁻¹ ^ 6 - 31 * (u : K)⁻¹ ^ 8 - 19 * (u : K)⁻¹ ^ 10 - 10 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16,
      -(u : K) ^ 5 - 3 * (u : K) ^ 3 - 7 * (u : K) - 11 * (u : K)⁻¹ - 14 * (u : K)⁻¹ ^ 3 - 15 * (u : K)⁻¹ ^ 5 - 15 * (u : K)⁻¹ ^ 7 - 12 * (u : K)⁻¹ ^ 9 - 9 * (u : K)⁻¹ ^ 11 - 6 * (u : K)⁻¹ ^ 13 - 3 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_10 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_12 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 14 - 3 * (u : K) ^ 12 - 6 * (u : K) ^ 10 - 9 * (u : K) ^ 8 - 12 * (u : K) ^ 6 - 15 * (u : K) ^ 4 - 15 * (u : K) ^ 2 - 14 - 10 * (u : K)⁻¹ ^ 2 - 6 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 19 + 4 * (u : K) ^ 17 + 10 * (u : K) ^ 15 + 18 * (u : K) ^ 13 + 27 * (u : K) ^ 11 + 35 * (u : K) ^ 9 + 40 * (u : K) ^ 7 + 40 * (u : K) ^ 5 + 35 * (u : K) ^ 3 + 27 * (u : K) + 17 * (u : K)⁻¹ + 9 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      -(u : K) ^ 13 - 4 * (u : K) ^ 11 - 10 * (u : K) ^ 9 - 19 * (u : K) ^ 7 - 31 * (u : K) ^ 5 - 45 * (u : K) ^ 3 - 58 * (u : K) - 68 * (u : K)⁻¹ - 71 * (u : K)⁻¹ ^ 3 - 67 * (u : K)⁻¹ ^ 5 - 58 * (u : K)⁻¹ ^ 7 - 45 * (u : K)⁻¹ ^ 9 - 31 * (u : K)⁻¹ ^ 11 - 19 * (u : K)⁻¹ ^ 13 - 10 * (u : K)⁻¹ ^ 15 - 4 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      (u : K) ^ 18 + 5 * (u : K) ^ 16 + 15 * (u : K) ^ 14 + 33 * (u : K) ^ 12 + 60 * (u : K) ^ 10 + 94 * (u : K) ^ 8 + 131 * (u : K) ^ 6 + 164 * (u : K) ^ 4 + 186 * (u : K) ^ 2 + 192 + 181 * (u : K)⁻¹ ^ 2 + 155 * (u : K)⁻¹ ^ 4 + 122 * (u : K)⁻¹ ^ 6 + 86 * (u : K)⁻¹ ^ 8 + 54 * (u : K)⁻¹ ^ 10 + 30 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_11 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_13 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 19 + 4 * (u : K) ^ 17 + 10 * (u : K) ^ 15 + 18 * (u : K) ^ 13 + 27 * (u : K) ^ 11 + 35 * (u : K) ^ 9 + 40 * (u : K) ^ 7 + 40 * (u : K) ^ 5 + 35 * (u : K) ^ 3 + 27 * (u : K) + 17 * (u : K)⁻¹ + 9 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 14 + 3 * (u : K) ^ 12 + 6 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 12 * (u : K) ^ 6 + 15 * (u : K) ^ 4 + 15 * (u : K) ^ 2 + 14 + 10 * (u : K)⁻¹ ^ 2 + 6 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8;
      (u : K) ^ 18 + 5 * (u : K) ^ 16 + 15 * (u : K) ^ 14 + 33 * (u : K) ^ 12 + 60 * (u : K) ^ 10 + 94 * (u : K) ^ 8 + 131 * (u : K) ^ 6 + 164 * (u : K) ^ 4 + 186 * (u : K) ^ 2 + 192 + 181 * (u : K)⁻¹ ^ 2 + 155 * (u : K)⁻¹ ^ 4 + 122 * (u : K)⁻¹ ^ 6 + 86 * (u : K)⁻¹ ^ 8 + 54 * (u : K)⁻¹ ^ 10 + 30 * (u : K)⁻¹ ^ 12 + 14 * (u : K)⁻¹ ^ 14 + 5 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18,
      (u : K) ^ 13 + 4 * (u : K) ^ 11 + 10 * (u : K) ^ 9 + 19 * (u : K) ^ 7 + 31 * (u : K) ^ 5 + 45 * (u : K) ^ 3 + 58 * (u : K) + 68 * (u : K)⁻¹ + 71 * (u : K)⁻¹ ^ 3 + 67 * (u : K)⁻¹ ^ 5 + 58 * (u : K)⁻¹ ^ 7 + 45 * (u : K)⁻¹ ^ 9 + 31 * (u : K)⁻¹ ^ 11 + 19 * (u : K)⁻¹ ^ 13 + 10 * (u : K)⁻¹ ^ 15 + 4 * (u : K)⁻¹ ^ 17 + (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_12 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_14 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![(u : K) ^ 16 + 4 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 18 * (u : K) ^ 10 + 27 * (u : K) ^ 8 + 35 * (u : K) ^ 6 + 40 * (u : K) ^ 4 + 40 * (u : K) ^ 2 + 35 + 27 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 9 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10,
      -(u : K) ^ 21 - 5 * (u : K) ^ 19 - 14 * (u : K) ^ 17 - 29 * (u : K) ^ 15 - 49 * (u : K) ^ 13 - 71 * (u : K) ^ 11 - 90 * (u : K) ^ 9 - 100 * (u : K) ^ 7 - 100 * (u : K) ^ 5 - 88 * (u : K) ^ 3 - 69 * (u : K) - 47 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 13 * (u : K)⁻¹ ^ 5 - 5 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9;
      (u : K) ^ 15 + 5 * (u : K) ^ 13 + 15 * (u : K) ^ 11 + 33 * (u : K) ^ 9 + 60 * (u : K) ^ 7 + 94 * (u : K) ^ 5 + 131 * (u : K) ^ 3 + 164 * (u : K) + 186 * (u : K)⁻¹ + 192 * (u : K)⁻¹ ^ 3 + 181 * (u : K)⁻¹ ^ 5 + 155 * (u : K)⁻¹ ^ 7 + 122 * (u : K)⁻¹ ^ 9 + 86 * (u : K)⁻¹ ^ 11 + 54 * (u : K)⁻¹ ^ 13 + 30 * (u : K)⁻¹ ^ 15 + 14 * (u : K)⁻¹ ^ 17 + 5 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21,
      -(u : K) ^ 20 - 6 * (u : K) ^ 18 - 20 * (u : K) ^ 16 - 49 * (u : K) ^ 14 - 98 * (u : K) ^ 12 - 168 * (u : K) ^ 10 - 254 * (u : K) ^ 8 - 344 * (u : K) ^ 6 - 423 * (u : K) ^ 4 - 474 * (u : K) ^ 2 - 488 - 461 * (u : K)⁻¹ ^ 2 - 400 * (u : K)⁻¹ ^ 4 - 318 * (u : K)⁻¹ ^ 6 - 231 * (u : K)⁻¹ ^ 8 - 151 * (u : K)⁻¹ ^ 10 - 88 * (u : K)⁻¹ ^ 12 - 45 * (u : K)⁻¹ ^ 14 - 19 * (u : K)⁻¹ ^ 16 - 6 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_13 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_15 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![-(u : K) ^ 21 - 5 * (u : K) ^ 19 - 14 * (u : K) ^ 17 - 29 * (u : K) ^ 15 - 49 * (u : K) ^ 13 - 71 * (u : K) ^ 11 - 90 * (u : K) ^ 9 - 100 * (u : K) ^ 7 - 100 * (u : K) ^ 5 - 88 * (u : K) ^ 3 - 69 * (u : K) - 47 * (u : K)⁻¹ - 27 * (u : K)⁻¹ ^ 3 - 13 * (u : K)⁻¹ ^ 5 - 5 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9,
      -(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 18 * (u : K) ^ 10 - 27 * (u : K) ^ 8 - 35 * (u : K) ^ 6 - 40 * (u : K) ^ 4 - 40 * (u : K) ^ 2 - 35 - 27 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 9 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10;
      -(u : K) ^ 20 - 6 * (u : K) ^ 18 - 20 * (u : K) ^ 16 - 49 * (u : K) ^ 14 - 98 * (u : K) ^ 12 - 168 * (u : K) ^ 10 - 254 * (u : K) ^ 8 - 344 * (u : K) ^ 6 - 423 * (u : K) ^ 4 - 474 * (u : K) ^ 2 - 488 - 461 * (u : K)⁻¹ ^ 2 - 400 * (u : K)⁻¹ ^ 4 - 318 * (u : K)⁻¹ ^ 6 - 231 * (u : K)⁻¹ ^ 8 - 151 * (u : K)⁻¹ ^ 10 - 88 * (u : K)⁻¹ ^ 12 - 45 * (u : K)⁻¹ ^ 14 - 19 * (u : K)⁻¹ ^ 16 - 6 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      -(u : K) ^ 15 - 5 * (u : K) ^ 13 - 15 * (u : K) ^ 11 - 33 * (u : K) ^ 9 - 60 * (u : K) ^ 7 - 94 * (u : K) ^ 5 - 131 * (u : K) ^ 3 - 164 * (u : K) - 186 * (u : K)⁻¹ - 192 * (u : K)⁻¹ ^ 3 - 181 * (u : K)⁻¹ ^ 5 - 155 * (u : K)⁻¹ ^ 7 - 122 * (u : K)⁻¹ ^ 9 - 86 * (u : K)⁻¹ ^ 11 - 54 * (u : K)⁻¹ ^ 13 - 30 * (u : K)⁻¹ ^ 15 - 14 * (u : K)⁻¹ ^ 17 - 5 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_14 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_16 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS)).1 =
    !![-(u : K) ^ 16 - 4 * (u : K) ^ 14 - 10 * (u : K) ^ 12 - 18 * (u : K) ^ 10 - 27 * (u : K) ^ 8 - 35 * (u : K) ^ 6 - 40 * (u : K) ^ 4 - 40 * (u : K) ^ 2 - 35 - 27 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 9 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      (u : K) ^ 21 + 5 * (u : K) ^ 19 + 14 * (u : K) ^ 17 + 29 * (u : K) ^ 15 + 49 * (u : K) ^ 13 + 71 * (u : K) ^ 11 + 90 * (u : K) ^ 9 + 100 * (u : K) ^ 7 + 100 * (u : K) ^ 5 + 88 * (u : K) ^ 3 + 69 * (u : K) + 47 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 13 * (u : K)⁻¹ ^ 5 + 5 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9;
      -(u : K) ^ 15 - 5 * (u : K) ^ 13 - 15 * (u : K) ^ 11 - 33 * (u : K) ^ 9 - 60 * (u : K) ^ 7 - 94 * (u : K) ^ 5 - 131 * (u : K) ^ 3 - 164 * (u : K) - 186 * (u : K)⁻¹ - 192 * (u : K)⁻¹ ^ 3 - 181 * (u : K)⁻¹ ^ 5 - 155 * (u : K)⁻¹ ^ 7 - 122 * (u : K)⁻¹ ^ 9 - 86 * (u : K)⁻¹ ^ 11 - 54 * (u : K)⁻¹ ^ 13 - 30 * (u : K)⁻¹ ^ 15 - 14 * (u : K)⁻¹ ^ 17 - 5 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 20 + 6 * (u : K) ^ 18 + 20 * (u : K) ^ 16 + 49 * (u : K) ^ 14 + 98 * (u : K) ^ 12 + 168 * (u : K) ^ 10 + 254 * (u : K) ^ 8 + 344 * (u : K) ^ 6 + 423 * (u : K) ^ 4 + 474 * (u : K) ^ 2 + 488 + 461 * (u : K)⁻¹ ^ 2 + 400 * (u : K)⁻¹ ^ 4 + 318 * (u : K)⁻¹ ^ 6 + 231 * (u : K)⁻¹ ^ 8 + 151 * (u : K)⁻¹ ^ 10 + 88 * (u : K)⁻¹ ^ 12 + 45 * (u : K)⁻¹ ^ 14 + 19 * (u : K)⁻¹ ^ 16 + 6 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_15 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_w2_17 : (rep u (wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS)).1 =
    !![(u : K) ^ 21 + 5 * (u : K) ^ 19 + 14 * (u : K) ^ 17 + 29 * (u : K) ^ 15 + 49 * (u : K) ^ 13 + 71 * (u : K) ^ 11 + 90 * (u : K) ^ 9 + 100 * (u : K) ^ 7 + 100 * (u : K) ^ 5 + 88 * (u : K) ^ 3 + 69 * (u : K) + 47 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 13 * (u : K)⁻¹ ^ 5 + 5 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      (u : K) ^ 16 + 4 * (u : K) ^ 14 + 10 * (u : K) ^ 12 + 18 * (u : K) ^ 10 + 27 * (u : K) ^ 8 + 35 * (u : K) ^ 6 + 40 * (u : K) ^ 4 + 40 * (u : K) ^ 2 + 35 + 27 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 9 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10;
      (u : K) ^ 20 + 6 * (u : K) ^ 18 + 20 * (u : K) ^ 16 + 49 * (u : K) ^ 14 + 98 * (u : K) ^ 12 + 168 * (u : K) ^ 10 + 254 * (u : K) ^ 8 + 344 * (u : K) ^ 6 + 423 * (u : K) ^ 4 + 474 * (u : K) ^ 2 + 488 + 461 * (u : K)⁻¹ ^ 2 + 400 * (u : K)⁻¹ ^ 4 + 318 * (u : K)⁻¹ ^ 6 + 231 * (u : K)⁻¹ ^ 8 + 151 * (u : K)⁻¹ ^ 10 + 88 * (u : K)⁻¹ ^ 12 + 45 * (u : K)⁻¹ ^ 14 + 19 * (u : K)⁻¹ ^ 16 + 6 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      (u : K) ^ 15 + 5 * (u : K) ^ 13 + 15 * (u : K) ^ 11 + 33 * (u : K) ^ 9 + 60 * (u : K) ^ 7 + 94 * (u : K) ^ 5 + 131 * (u : K) ^ 3 + 164 * (u : K) + 186 * (u : K)⁻¹ + 192 * (u : K)⁻¹ ^ 3 + 181 * (u : K)⁻¹ ^ 5 + 155 * (u : K)⁻¹ ^ 7 + 122 * (u : K)⁻¹ ^ 9 + 86 * (u : K)⁻¹ ^ 11 + 54 * (u : K)⁻¹ ^ 13 + 30 * (u : K)⁻¹ ^ 15 + 14 * (u : K)⁻¹ ^ 17 + 5 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_w2_16 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h59_wp_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 3,
      (u : K) ^ 2 + 1;
      (u : K) ^ 2,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_2 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 2 + 1,
      -(u : K) ^ 3;
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3,
      -(u : K) ^ 2] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ))).1 =
    !![(u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2;
      (u : K) ^ 4 + (u : K) ^ 2 + 1,
      (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_4 u hd, rT_3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS)).1 =
    !![(u : K) ^ 4 + 2 * (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2,
      -(u : K) ^ 5 - (u : K) ^ 3;
      (u : K) ^ 3 + 2 * (u : K) + 2 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ))).1 =
    !![(u : K) ^ 9 + 2 * (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3,
      (u : K) ^ 8 + 3 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      (u : K) ^ 8 + 2 * (u : K) ^ 6 + 2 * (u : K) ^ 4 + 2 * (u : K) ^ 2 + 1,
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 7 * (u : K) + 7 * (u : K)⁻¹ + 6 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_6 u hd, rT_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS)).1 =
    !![(u : K) ^ 8 + 3 * (u : K) ^ 6 + 4 * (u : K) ^ 4 + 5 * (u : K) ^ 2 + 4 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      -(u : K) ^ 9 - 2 * (u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3;
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 7 * (u : K) + 7 * (u : K)⁻¹ + 6 * (u : K)⁻¹ ^ 3 + 4 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9,
      -(u : K) ^ 8 - 2 * (u : K) ^ 6 - 2 * (u : K) ^ 4 - 2 * (u : K) ^ 2 - 1] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ))).1 =
    !![(u : K) + 3 * (u : K)⁻¹ + 4 * (u : K)⁻¹ ^ 3 + 5 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + 3 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 9 * (u : K) ^ 10 - 13 * (u : K) ^ 8 - 17 * (u : K) ^ 6 - 20 * (u : K) ^ 4 - 22 * (u : K) ^ 2 - 22 - 19 * (u : K)⁻¹ ^ 2 - 15 * (u : K)⁻¹ ^ 4 - 10 * (u : K)⁻¹ ^ 6 - 6 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12;
      1 + 3 * (u : K)⁻¹ ^ 2 + 5 * (u : K)⁻¹ ^ 4 + 7 * (u : K)⁻¹ ^ 6 + 7 * (u : K)⁻¹ ^ 8 + 6 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + 3 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 11 * (u : K) ^ 9 - 17 * (u : K) ^ 7 - 23 * (u : K) ^ 5 - 29 * (u : K) ^ 3 - 33 * (u : K) - 35 * (u : K)⁻¹ - 33 * (u : K)⁻¹ ^ 3 - 28 * (u : K)⁻¹ ^ 5 - 21 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 8 * (u : K)⁻¹ ^ 11 - 4 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_8 u hd, rT_m7 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS)).1 =
    !![-(u : K) ^ 16 - 3 * (u : K) ^ 14 - 5 * (u : K) ^ 12 - 9 * (u : K) ^ 10 - 13 * (u : K) ^ 8 - 17 * (u : K) ^ 6 - 20 * (u : K) ^ 4 - 22 * (u : K) ^ 2 - 22 - 19 * (u : K)⁻¹ ^ 2 - 15 * (u : K)⁻¹ ^ 4 - 10 * (u : K)⁻¹ ^ 6 - 6 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      -(u : K) - 3 * (u : K)⁻¹ - 4 * (u : K)⁻¹ ^ 3 - 5 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - 3 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13;
      -(u : K) ^ 15 - 3 * (u : K) ^ 13 - 6 * (u : K) ^ 11 - 11 * (u : K) ^ 9 - 17 * (u : K) ^ 7 - 23 * (u : K) ^ 5 - 29 * (u : K) ^ 3 - 33 * (u : K) - 35 * (u : K)⁻¹ - 33 * (u : K)⁻¹ ^ 3 - 28 * (u : K)⁻¹ ^ 5 - 21 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 8 * (u : K)⁻¹ ^ 11 - 4 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      -1 - 3 * (u : K)⁻¹ ^ 2 - 5 * (u : K)⁻¹ ^ 4 - 7 * (u : K)⁻¹ ^ 6 - 7 * (u : K)⁻¹ ^ 8 - 6 * (u : K)⁻¹ ^ 10 - 4 * (u : K)⁻¹ ^ 12 - 3 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 13 - 3 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 9 * (u : K) ^ 7 - 13 * (u : K) ^ 5 - 17 * (u : K) ^ 3 - 20 * (u : K) - 22 * (u : K)⁻¹ - 22 * (u : K)⁻¹ ^ 3 - 19 * (u : K)⁻¹ ^ 5 - 15 * (u : K)⁻¹ ^ 7 - 10 * (u : K)⁻¹ ^ 9 - 6 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      (u : K) ^ 18 + 4 * (u : K) ^ 16 + 9 * (u : K) ^ 14 + 17 * (u : K) ^ 12 + 27 * (u : K) ^ 10 + 39 * (u : K) ^ 8 + 50 * (u : K) ^ 6 + 58 * (u : K) ^ 4 + 61 * (u : K) ^ 2 + 59 + 51 * (u : K)⁻¹ ^ 2 + 40 * (u : K)⁻¹ ^ 4 + 28 * (u : K)⁻¹ ^ 6 + 17 * (u : K)⁻¹ ^ 8 + 9 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      -(u : K) ^ 12 - 3 * (u : K) ^ 10 - 6 * (u : K) ^ 8 - 11 * (u : K) ^ 6 - 17 * (u : K) ^ 4 - 23 * (u : K) ^ 2 - 29 - 33 * (u : K)⁻¹ ^ 2 - 35 * (u : K)⁻¹ ^ 4 - 33 * (u : K)⁻¹ ^ 6 - 28 * (u : K)⁻¹ ^ 8 - 21 * (u : K)⁻¹ ^ 10 - 14 * (u : K)⁻¹ ^ 12 - 8 * (u : K)⁻¹ ^ 14 - 4 * (u : K)⁻¹ ^ 16 - (u : K)⁻¹ ^ 18,
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 20 * (u : K) ^ 11 + 34 * (u : K) ^ 9 + 51 * (u : K) ^ 7 + 69 * (u : K) ^ 5 + 84 * (u : K) ^ 3 + 94 * (u : K) + 96 * (u : K)⁻¹ + 89 * (u : K)⁻¹ ^ 3 + 75 * (u : K)⁻¹ ^ 5 + 57 * (u : K)⁻¹ ^ 7 + 39 * (u : K)⁻¹ ^ 9 + 23 * (u : K)⁻¹ ^ 11 + 12 * (u : K)⁻¹ ^ 13 + 5 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_10 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 18 + 4 * (u : K) ^ 16 + 9 * (u : K) ^ 14 + 17 * (u : K) ^ 12 + 27 * (u : K) ^ 10 + 39 * (u : K) ^ 8 + 50 * (u : K) ^ 6 + 58 * (u : K) ^ 4 + 61 * (u : K) ^ 2 + 59 + 51 * (u : K)⁻¹ ^ 2 + 40 * (u : K)⁻¹ ^ 4 + 28 * (u : K)⁻¹ ^ 6 + 17 * (u : K)⁻¹ ^ 8 + 9 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      (u : K) ^ 13 + 3 * (u : K) ^ 11 + 5 * (u : K) ^ 9 + 9 * (u : K) ^ 7 + 13 * (u : K) ^ 5 + 17 * (u : K) ^ 3 + 20 * (u : K) + 22 * (u : K)⁻¹ + 22 * (u : K)⁻¹ ^ 3 + 19 * (u : K)⁻¹ ^ 5 + 15 * (u : K)⁻¹ ^ 7 + 10 * (u : K)⁻¹ ^ 9 + 6 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15;
      (u : K) ^ 17 + 4 * (u : K) ^ 15 + 10 * (u : K) ^ 13 + 20 * (u : K) ^ 11 + 34 * (u : K) ^ 9 + 51 * (u : K) ^ 7 + 69 * (u : K) ^ 5 + 84 * (u : K) ^ 3 + 94 * (u : K) + 96 * (u : K)⁻¹ + 89 * (u : K)⁻¹ ^ 3 + 75 * (u : K)⁻¹ ^ 5 + 57 * (u : K)⁻¹ ^ 7 + 39 * (u : K)⁻¹ ^ 9 + 23 * (u : K)⁻¹ ^ 11 + 12 * (u : K)⁻¹ ^ 13 + 5 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      (u : K) ^ 12 + 3 * (u : K) ^ 10 + 6 * (u : K) ^ 8 + 11 * (u : K) ^ 6 + 17 * (u : K) ^ 4 + 23 * (u : K) ^ 2 + 29 + 33 * (u : K)⁻¹ ^ 2 + 35 * (u : K)⁻¹ ^ 4 + 33 * (u : K)⁻¹ ^ 6 + 28 * (u : K)⁻¹ ^ 8 + 21 * (u : K)⁻¹ ^ 10 + 14 * (u : K)⁻¹ ^ 12 + 8 * (u : K)⁻¹ ^ 14 + 4 * (u : K)⁻¹ ^ 16 + (u : K)⁻¹ ^ 18] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![(u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 17 * (u : K) ^ 9 + 27 * (u : K) ^ 7 + 39 * (u : K) ^ 5 + 50 * (u : K) ^ 3 + 58 * (u : K) + 61 * (u : K)⁻¹ + 59 * (u : K)⁻¹ ^ 3 + 51 * (u : K)⁻¹ ^ 5 + 40 * (u : K)⁻¹ ^ 7 + 28 * (u : K)⁻¹ ^ 9 + 17 * (u : K)⁻¹ ^ 11 + 9 * (u : K)⁻¹ ^ 13 + 4 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17,
      -(u : K) ^ 20 - 5 * (u : K) ^ 18 - 13 * (u : K) ^ 16 - 27 * (u : K) ^ 14 - 48 * (u : K) ^ 12 - 74 * (u : K) ^ 10 - 103 * (u : K) ^ 8 - 130 * (u : K) ^ 6 - 149 * (u : K) ^ 4 - 156 * (u : K) ^ 2 - 149 - 131 * (u : K)⁻¹ ^ 2 - 104 * (u : K)⁻¹ ^ 4 - 75 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 27 * (u : K)⁻¹ ^ 10 - 13 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16;
      (u : K) ^ 14 + 4 * (u : K) ^ 12 + 10 * (u : K) ^ 10 + 20 * (u : K) ^ 8 + 34 * (u : K) ^ 6 + 51 * (u : K) ^ 4 + 69 * (u : K) ^ 2 + 84 + 94 * (u : K)⁻¹ ^ 2 + 96 * (u : K)⁻¹ ^ 4 + 89 * (u : K)⁻¹ ^ 6 + 75 * (u : K)⁻¹ ^ 8 + 57 * (u : K)⁻¹ ^ 10 + 39 * (u : K)⁻¹ ^ 12 + 23 * (u : K)⁻¹ ^ 14 + 12 * (u : K)⁻¹ ^ 16 + 5 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20,
      -(u : K) ^ 19 - 5 * (u : K) ^ 17 - 14 * (u : K) ^ 15 - 31 * (u : K) ^ 13 - 58 * (u : K) ^ 11 - 94 * (u : K) ^ 9 - 137 * (u : K) ^ 7 - 181 * (u : K) ^ 5 - 218 * (u : K) ^ 3 - 241 * (u : K) - 244 * (u : K)⁻¹ - 227 * (u : K)⁻¹ ^ 3 - 193 * (u : K)⁻¹ ^ 5 - 150 * (u : K)⁻¹ ^ 7 - 105 * (u : K)⁻¹ ^ 9 - 66 * (u : K)⁻¹ ^ 11 - 36 * (u : K)⁻¹ ^ 13 - 17 * (u : K)⁻¹ ^ 15 - 6 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_12 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_14 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![-(u : K) ^ 20 - 5 * (u : K) ^ 18 - 13 * (u : K) ^ 16 - 27 * (u : K) ^ 14 - 48 * (u : K) ^ 12 - 74 * (u : K) ^ 10 - 103 * (u : K) ^ 8 - 130 * (u : K) ^ 6 - 149 * (u : K) ^ 4 - 156 * (u : K) ^ 2 - 149 - 131 * (u : K)⁻¹ ^ 2 - 104 * (u : K)⁻¹ ^ 4 - 75 * (u : K)⁻¹ ^ 6 - 48 * (u : K)⁻¹ ^ 8 - 27 * (u : K)⁻¹ ^ 10 - 13 * (u : K)⁻¹ ^ 12 - 5 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16,
      -(u : K) ^ 15 - 4 * (u : K) ^ 13 - 9 * (u : K) ^ 11 - 17 * (u : K) ^ 9 - 27 * (u : K) ^ 7 - 39 * (u : K) ^ 5 - 50 * (u : K) ^ 3 - 58 * (u : K) - 61 * (u : K)⁻¹ - 59 * (u : K)⁻¹ ^ 3 - 51 * (u : K)⁻¹ ^ 5 - 40 * (u : K)⁻¹ ^ 7 - 28 * (u : K)⁻¹ ^ 9 - 17 * (u : K)⁻¹ ^ 11 - 9 * (u : K)⁻¹ ^ 13 - 4 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17;
      -(u : K) ^ 19 - 5 * (u : K) ^ 17 - 14 * (u : K) ^ 15 - 31 * (u : K) ^ 13 - 58 * (u : K) ^ 11 - 94 * (u : K) ^ 9 - 137 * (u : K) ^ 7 - 181 * (u : K) ^ 5 - 218 * (u : K) ^ 3 - 241 * (u : K) - 244 * (u : K)⁻¹ - 227 * (u : K)⁻¹ ^ 3 - 193 * (u : K)⁻¹ ^ 5 - 150 * (u : K)⁻¹ ^ 7 - 105 * (u : K)⁻¹ ^ 9 - 66 * (u : K)⁻¹ ^ 11 - 36 * (u : K)⁻¹ ^ 13 - 17 * (u : K)⁻¹ ^ 15 - 6 * (u : K)⁻¹ ^ 17 - (u : K)⁻¹ ^ 19,
      -(u : K) ^ 14 - 4 * (u : K) ^ 12 - 10 * (u : K) ^ 10 - 20 * (u : K) ^ 8 - 34 * (u : K) ^ 6 - 51 * (u : K) ^ 4 - 69 * (u : K) ^ 2 - 84 - 94 * (u : K)⁻¹ ^ 2 - 96 * (u : K)⁻¹ ^ 4 - 89 * (u : K)⁻¹ ^ 6 - 75 * (u : K)⁻¹ ^ 8 - 57 * (u : K)⁻¹ ^ 10 - 39 * (u : K)⁻¹ ^ 12 - 23 * (u : K)⁻¹ ^ 14 - 12 * (u : K)⁻¹ ^ 16 - 5 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_13 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wp_15 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 19 - 5 * (u : K) ^ 17 - 13 * (u : K) ^ 15 - 27 * (u : K) ^ 13 - 48 * (u : K) ^ 11 - 74 * (u : K) ^ 9 - 103 * (u : K) ^ 7 - 130 * (u : K) ^ 5 - 149 * (u : K) ^ 3 - 156 * (u : K) - 149 * (u : K)⁻¹ - 131 * (u : K)⁻¹ ^ 3 - 104 * (u : K)⁻¹ ^ 5 - 75 * (u : K)⁻¹ ^ 7 - 48 * (u : K)⁻¹ ^ 9 - 27 * (u : K)⁻¹ ^ 11 - 13 * (u : K)⁻¹ ^ 13 - 5 * (u : K)⁻¹ ^ 15 - (u : K)⁻¹ ^ 17,
      (u : K) ^ 20 + 5 * (u : K) ^ 18 + 12 * (u : K) ^ 16 + 23 * (u : K) ^ 14 + 39 * (u : K) ^ 12 + 57 * (u : K) ^ 10 + 76 * (u : K) ^ 8 + 91 * (u : K) ^ 6 + 99 * (u : K) ^ 4 + 98 * (u : K) ^ 2 + 88 + 72 * (u : K)⁻¹ ^ 2 + 53 * (u : K)⁻¹ ^ 4 + 35 * (u : K)⁻¹ ^ 6 + 20 * (u : K)⁻¹ ^ 8 + 10 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      -(u : K) ^ 18 - 5 * (u : K) ^ 16 - 14 * (u : K) ^ 14 - 31 * (u : K) ^ 12 - 58 * (u : K) ^ 10 - 94 * (u : K) ^ 8 - 137 * (u : K) ^ 6 - 181 * (u : K) ^ 4 - 218 * (u : K) ^ 2 - 241 - 244 * (u : K)⁻¹ ^ 2 - 227 * (u : K)⁻¹ ^ 4 - 193 * (u : K)⁻¹ ^ 6 - 150 * (u : K)⁻¹ ^ 8 - 105 * (u : K)⁻¹ ^ 10 - 66 * (u : K)⁻¹ ^ 12 - 36 * (u : K)⁻¹ ^ 14 - 17 * (u : K)⁻¹ ^ 16 - 6 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 19 + 5 * (u : K) ^ 17 + 13 * (u : K) ^ 15 + 27 * (u : K) ^ 13 + 48 * (u : K) ^ 11 + 74 * (u : K) ^ 9 + 103 * (u : K) ^ 7 + 130 * (u : K) ^ 5 + 149 * (u : K) ^ 3 + 157 * (u : K) + 150 * (u : K)⁻¹ + 131 * (u : K)⁻¹ ^ 3 + 104 * (u : K)⁻¹ ^ 5 + 75 * (u : K)⁻¹ ^ 7 + 48 * (u : K)⁻¹ ^ 9 + 27 * (u : K)⁻¹ ^ 11 + 13 * (u : K)⁻¹ ^ 13 + 5 * (u : K)⁻¹ ^ 15 + (u : K)⁻¹ ^ 17] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wp_14 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_1 : (rep u (wT ^ (1 : ℤ))).1 =
    !![(u : K),
      1;
      0,
      (u : K)⁻¹] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  exact rT_1 u hd

theorem h59_wq_2 : (rep u (wT ^ (1 : ℤ) * wS)).1 =
    !![1,
      -(u : K);
      (u : K)⁻¹,
      0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_1 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_3 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ))).1 =
    !![(u : K)⁻¹ ^ 6,
      -(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5;
      (u : K)⁻¹ ^ 7,
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_2 u hd, rT_m6 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_4 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS)).1 =
    !![-(u : K) ^ 7 - (u : K) ^ 5 - (u : K) ^ 3 - (u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5,
      -(u : K)⁻¹ ^ 6;
      -(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6,
      -(u : K)⁻¹ ^ 7] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_3 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_5 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 4 - (u : K) ^ 2 - 1 - (u : K)⁻¹ ^ 2 - (u : K)⁻¹ ^ 4 - (u : K)⁻¹ ^ 6 - (u : K)⁻¹ ^ 8,
      (u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      -(u : K) - (u : K)⁻¹ - (u : K)⁻¹ ^ 3 - (u : K)⁻¹ ^ 5 - (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9,
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_4 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_6 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 9 + 2 * (u : K) ^ 7 + 3 * (u : K) ^ 5 + 3 * (u : K) ^ 3 + 3 * (u : K) + 3 * (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + 2 * (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7,
      (u : K) ^ 4 + (u : K) ^ 2 + 1 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8;
      (u : K) ^ 6 + 2 * (u : K) ^ 4 + 3 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 2 * (u : K)⁻¹ ^ 4 + 2 * (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8,
      (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_5 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_7 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ))).1 =
    !![(u : K) ^ 4 + 2 * (u : K) ^ 2 + 3 + 3 * (u : K)⁻¹ ^ 2 + 3 * (u : K)⁻¹ ^ 4 + 3 * (u : K)⁻¹ ^ 6 + 2 * (u : K)⁻¹ ^ 8 + 2 * (u : K)⁻¹ ^ 10 + (u : K)⁻¹ ^ 12,
      -(u : K) ^ 13 - 3 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 8 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 13 * (u : K) ^ 3 - 13 * (u : K) - 12 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 5 * (u : K)⁻¹ ^ 7 - 3 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11;
      (u : K) + 2 * (u : K)⁻¹ + 3 * (u : K)⁻¹ ^ 3 + 3 * (u : K)⁻¹ ^ 5 + 3 * (u : K)⁻¹ ^ 7 + 2 * (u : K)⁻¹ ^ 9 + 2 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 11 * (u : K) ^ 2 - 12 - 12 * (u : K)⁻¹ ^ 2 - 10 * (u : K)⁻¹ ^ 4 - 8 * (u : K)⁻¹ ^ 6 - 5 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_6 u hd, rT_m5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_8 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 13 - 3 * (u : K) ^ 11 - 5 * (u : K) ^ 9 - 8 * (u : K) ^ 7 - 11 * (u : K) ^ 5 - 13 * (u : K) ^ 3 - 13 * (u : K) - 12 * (u : K)⁻¹ - 10 * (u : K)⁻¹ ^ 3 - 8 * (u : K)⁻¹ ^ 5 - 5 * (u : K)⁻¹ ^ 7 - 3 * (u : K)⁻¹ ^ 9 - (u : K)⁻¹ ^ 11,
      -(u : K) ^ 4 - 2 * (u : K) ^ 2 - 3 - 3 * (u : K)⁻¹ ^ 2 - 3 * (u : K)⁻¹ ^ 4 - 3 * (u : K)⁻¹ ^ 6 - 2 * (u : K)⁻¹ ^ 8 - 2 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12;
      -(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 11 * (u : K) ^ 2 - 12 - 12 * (u : K)⁻¹ ^ 2 - 10 * (u : K)⁻¹ ^ 4 - 8 * (u : K)⁻¹ ^ 6 - 5 * (u : K)⁻¹ ^ 8 - 3 * (u : K)⁻¹ ^ 10 - (u : K)⁻¹ ^ 12,
      -(u : K) - 2 * (u : K)⁻¹ - 3 * (u : K)⁻¹ ^ 3 - 3 * (u : K)⁻¹ ^ 5 - 3 * (u : K)⁻¹ ^ 7 - 2 * (u : K)⁻¹ ^ 9 - 2 * (u : K)⁻¹ ^ 11 - (u : K)⁻¹ ^ 13] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_7 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_9 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ))).1 =
    !![-(u : K) ^ 10 - 3 * (u : K) ^ 8 - 5 * (u : K) ^ 6 - 8 * (u : K) ^ 4 - 11 * (u : K) ^ 2 - 13 - 13 * (u : K)⁻¹ ^ 2 - 12 * (u : K)⁻¹ ^ 4 - 10 * (u : K)⁻¹ ^ 6 - 8 * (u : K)⁻¹ ^ 8 - 5 * (u : K)⁻¹ ^ 10 - 3 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      (u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 16 * (u : K) ^ 9 + 23 * (u : K) ^ 7 + 30 * (u : K) ^ 5 + 34 * (u : K) ^ 3 + 35 * (u : K) + 32 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 21 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 8 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13;
      -(u : K) ^ 7 - 3 * (u : K) ^ 5 - 5 * (u : K) ^ 3 - 8 * (u : K) - 11 * (u : K)⁻¹ - 12 * (u : K)⁻¹ ^ 3 - 12 * (u : K)⁻¹ ^ 5 - 10 * (u : K)⁻¹ ^ 7 - 8 * (u : K)⁻¹ ^ 9 - 5 * (u : K)⁻¹ ^ 11 - 3 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      (u : K) ^ 12 + 4 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 23 * (u : K) ^ 4 + 29 * (u : K) ^ 2 + 32 + 31 * (u : K)⁻¹ ^ 2 + 27 * (u : K)⁻¹ ^ 4 + 21 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 8 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_8 u hd, rT_m3 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_10 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS)).1 =
    !![(u : K) ^ 15 + 4 * (u : K) ^ 13 + 9 * (u : K) ^ 11 + 16 * (u : K) ^ 9 + 23 * (u : K) ^ 7 + 30 * (u : K) ^ 5 + 34 * (u : K) ^ 3 + 35 * (u : K) + 32 * (u : K)⁻¹ + 27 * (u : K)⁻¹ ^ 3 + 21 * (u : K)⁻¹ ^ 5 + 14 * (u : K)⁻¹ ^ 7 + 8 * (u : K)⁻¹ ^ 9 + 4 * (u : K)⁻¹ ^ 11 + (u : K)⁻¹ ^ 13,
      (u : K) ^ 10 + 3 * (u : K) ^ 8 + 5 * (u : K) ^ 6 + 8 * (u : K) ^ 4 + 11 * (u : K) ^ 2 + 13 + 13 * (u : K)⁻¹ ^ 2 + 12 * (u : K)⁻¹ ^ 4 + 10 * (u : K)⁻¹ ^ 6 + 8 * (u : K)⁻¹ ^ 8 + 5 * (u : K)⁻¹ ^ 10 + 3 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14;
      (u : K) ^ 12 + 4 * (u : K) ^ 10 + 9 * (u : K) ^ 8 + 16 * (u : K) ^ 6 + 23 * (u : K) ^ 4 + 29 * (u : K) ^ 2 + 32 + 31 * (u : K)⁻¹ ^ 2 + 27 * (u : K)⁻¹ ^ 4 + 21 * (u : K)⁻¹ ^ 6 + 14 * (u : K)⁻¹ ^ 8 + 8 * (u : K)⁻¹ ^ 10 + 4 * (u : K)⁻¹ ^ 12 + (u : K)⁻¹ ^ 14,
      (u : K) ^ 7 + 3 * (u : K) ^ 5 + 5 * (u : K) ^ 3 + 8 * (u : K) + 11 * (u : K)⁻¹ + 12 * (u : K)⁻¹ ^ 3 + 12 * (u : K)⁻¹ ^ 5 + 10 * (u : K)⁻¹ ^ 7 + 8 * (u : K)⁻¹ ^ 9 + 5 * (u : K)⁻¹ ^ 11 + 3 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_9 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_11 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ))).1 =
    !![(u : K) ^ 13 + 4 * (u : K) ^ 11 + 9 * (u : K) ^ 9 + 16 * (u : K) ^ 7 + 23 * (u : K) ^ 5 + 30 * (u : K) ^ 3 + 34 * (u : K) + 35 * (u : K)⁻¹ + 32 * (u : K)⁻¹ ^ 3 + 27 * (u : K)⁻¹ ^ 5 + 21 * (u : K)⁻¹ ^ 7 + 14 * (u : K)⁻¹ ^ 9 + 8 * (u : K)⁻¹ ^ 11 + 4 * (u : K)⁻¹ ^ 13 + (u : K)⁻¹ ^ 15,
      -(u : K) ^ 16 - 5 * (u : K) ^ 14 - 12 * (u : K) ^ 12 - 22 * (u : K) ^ 10 - 34 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 53 * (u : K) ^ 4 - 56 * (u : K) ^ 2 - 54 - 47 * (u : K)⁻¹ ^ 2 - 38 * (u : K)⁻¹ ^ 4 - 27 * (u : K)⁻¹ ^ 6 - 17 * (u : K)⁻¹ ^ 8 - 9 * (u : K)⁻¹ ^ 10 - 4 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14;
      (u : K) ^ 10 + 4 * (u : K) ^ 8 + 9 * (u : K) ^ 6 + 16 * (u : K) ^ 4 + 23 * (u : K) ^ 2 + 29 + 32 * (u : K)⁻¹ ^ 2 + 31 * (u : K)⁻¹ ^ 4 + 27 * (u : K)⁻¹ ^ 6 + 21 * (u : K)⁻¹ ^ 8 + 14 * (u : K)⁻¹ ^ 10 + 8 * (u : K)⁻¹ ^ 12 + 4 * (u : K)⁻¹ ^ 14 + (u : K)⁻¹ ^ 16,
      -(u : K) ^ 13 - 5 * (u : K) ^ 11 - 12 * (u : K) ^ 9 - 22 * (u : K) ^ 7 - 34 * (u : K) ^ 5 - 44 * (u : K) ^ 3 - 50 * (u : K) - 51 * (u : K)⁻¹ - 46 * (u : K)⁻¹ ^ 3 - 38 * (u : K)⁻¹ ^ 5 - 27 * (u : K)⁻¹ ^ 7 - 17 * (u : K)⁻¹ ^ 9 - 9 * (u : K)⁻¹ ^ 11 - 4 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_10 u hd, rT_m2 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_12 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ) * wS)).1 =
    !![-(u : K) ^ 16 - 5 * (u : K) ^ 14 - 12 * (u : K) ^ 12 - 22 * (u : K) ^ 10 - 34 * (u : K) ^ 8 - 45 * (u : K) ^ 6 - 53 * (u : K) ^ 4 - 56 * (u : K) ^ 2 - 54 - 47 * (u : K)⁻¹ ^ 2 - 38 * (u : K)⁻¹ ^ 4 - 27 * (u : K)⁻¹ ^ 6 - 17 * (u : K)⁻¹ ^ 8 - 9 * (u : K)⁻¹ ^ 10 - 4 * (u : K)⁻¹ ^ 12 - (u : K)⁻¹ ^ 14,
      -(u : K) ^ 13 - 4 * (u : K) ^ 11 - 9 * (u : K) ^ 9 - 16 * (u : K) ^ 7 - 23 * (u : K) ^ 5 - 30 * (u : K) ^ 3 - 34 * (u : K) - 35 * (u : K)⁻¹ - 32 * (u : K)⁻¹ ^ 3 - 27 * (u : K)⁻¹ ^ 5 - 21 * (u : K)⁻¹ ^ 7 - 14 * (u : K)⁻¹ ^ 9 - 8 * (u : K)⁻¹ ^ 11 - 4 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15;
      -(u : K) ^ 13 - 5 * (u : K) ^ 11 - 12 * (u : K) ^ 9 - 22 * (u : K) ^ 7 - 34 * (u : K) ^ 5 - 44 * (u : K) ^ 3 - 50 * (u : K) - 51 * (u : K)⁻¹ - 46 * (u : K)⁻¹ ^ 3 - 38 * (u : K)⁻¹ ^ 5 - 27 * (u : K)⁻¹ ^ 7 - 17 * (u : K)⁻¹ ^ 9 - 9 * (u : K)⁻¹ ^ 11 - 4 * (u : K)⁻¹ ^ 13 - (u : K)⁻¹ ^ 15,
      -(u : K) ^ 10 - 4 * (u : K) ^ 8 - 9 * (u : K) ^ 6 - 16 * (u : K) ^ 4 - 23 * (u : K) ^ 2 - 29 - 32 * (u : K)⁻¹ ^ 2 - 31 * (u : K)⁻¹ ^ 4 - 27 * (u : K)⁻¹ ^ 6 - 21 * (u : K)⁻¹ ^ 8 - 14 * (u : K)⁻¹ ^ 10 - 8 * (u : K)⁻¹ ^ 12 - 4 * (u : K)⁻¹ ^ 14 - (u : K)⁻¹ ^ 16] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_11 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_13 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ))).1 =
    !![-(u : K) ^ 21 - 5 * (u : K) ^ 19 - 12 * (u : K) ^ 17 - 22 * (u : K) ^ 15 - 34 * (u : K) ^ 13 - 45 * (u : K) ^ 11 - 53 * (u : K) ^ 9 - 56 * (u : K) ^ 7 - 54 * (u : K) ^ 5 - 47 * (u : K) ^ 3 - 38 * (u : K) - 27 * (u : K)⁻¹ - 17 * (u : K)⁻¹ ^ 3 - 9 * (u : K)⁻¹ ^ 5 - 4 * (u : K)⁻¹ ^ 7 - (u : K)⁻¹ ^ 9,
      -(u : K) ^ 20 - 6 * (u : K) ^ 18 - 18 * (u : K) ^ 16 - 40 * (u : K) ^ 14 - 74 * (u : K) ^ 12 - 118 * (u : K) ^ 10 - 167 * (u : K) ^ 8 - 214 * (u : K) ^ 6 - 251 * (u : K) ^ 4 - 271 * (u : K) ^ 2 - 271 - 252 * (u : K)⁻¹ ^ 2 - 217 * (u : K)⁻¹ ^ 4 - 173 * (u : K)⁻¹ ^ 6 - 127 * (u : K)⁻¹ ^ 8 - 85 * (u : K)⁻¹ ^ 10 - 52 * (u : K)⁻¹ ^ 12 - 28 * (u : K)⁻¹ ^ 14 - 13 * (u : K)⁻¹ ^ 16 - 5 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20;
      -(u : K) ^ 18 - 5 * (u : K) ^ 16 - 12 * (u : K) ^ 14 - 22 * (u : K) ^ 12 - 34 * (u : K) ^ 10 - 44 * (u : K) ^ 8 - 50 * (u : K) ^ 6 - 51 * (u : K) ^ 4 - 46 * (u : K) ^ 2 - 38 - 27 * (u : K)⁻¹ ^ 2 - 17 * (u : K)⁻¹ ^ 4 - 9 * (u : K)⁻¹ ^ 6 - 4 * (u : K)⁻¹ ^ 8 - (u : K)⁻¹ ^ 10,
      -(u : K) ^ 17 - 6 * (u : K) ^ 15 - 18 * (u : K) ^ 13 - 40 * (u : K) ^ 11 - 74 * (u : K) ^ 9 - 117 * (u : K) ^ 7 - 163 * (u : K) ^ 5 - 205 * (u : K) ^ 3 - 234 * (u : K) - 245 * (u : K)⁻¹ - 235 * (u : K)⁻¹ ^ 3 - 208 * (u : K)⁻¹ ^ 5 - 169 * (u : K)⁻¹ ^ 7 - 126 * (u : K)⁻¹ ^ 9 - 85 * (u : K)⁻¹ ^ 11 - 52 * (u : K)⁻¹ ^ 13 - 28 * (u : K)⁻¹ ^ 15 - 13 * (u : K)⁻¹ ^ 17 - 5 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_12 u hd, rT_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_14 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS)).1 =
    !![-(u : K) ^ 20 - 6 * (u : K) ^ 18 - 18 * (u : K) ^ 16 - 40 * (u : K) ^ 14 - 74 * (u : K) ^ 12 - 118 * (u : K) ^ 10 - 167 * (u : K) ^ 8 - 214 * (u : K) ^ 6 - 251 * (u : K) ^ 4 - 271 * (u : K) ^ 2 - 271 - 252 * (u : K)⁻¹ ^ 2 - 217 * (u : K)⁻¹ ^ 4 - 173 * (u : K)⁻¹ ^ 6 - 127 * (u : K)⁻¹ ^ 8 - 85 * (u : K)⁻¹ ^ 10 - 52 * (u : K)⁻¹ ^ 12 - 28 * (u : K)⁻¹ ^ 14 - 13 * (u : K)⁻¹ ^ 16 - 5 * (u : K)⁻¹ ^ 18 - (u : K)⁻¹ ^ 20,
      (u : K) ^ 21 + 5 * (u : K) ^ 19 + 12 * (u : K) ^ 17 + 22 * (u : K) ^ 15 + 34 * (u : K) ^ 13 + 45 * (u : K) ^ 11 + 53 * (u : K) ^ 9 + 56 * (u : K) ^ 7 + 54 * (u : K) ^ 5 + 47 * (u : K) ^ 3 + 38 * (u : K) + 27 * (u : K)⁻¹ + 17 * (u : K)⁻¹ ^ 3 + 9 * (u : K)⁻¹ ^ 5 + 4 * (u : K)⁻¹ ^ 7 + (u : K)⁻¹ ^ 9;
      -(u : K) ^ 17 - 6 * (u : K) ^ 15 - 18 * (u : K) ^ 13 - 40 * (u : K) ^ 11 - 74 * (u : K) ^ 9 - 117 * (u : K) ^ 7 - 163 * (u : K) ^ 5 - 205 * (u : K) ^ 3 - 234 * (u : K) - 245 * (u : K)⁻¹ - 235 * (u : K)⁻¹ ^ 3 - 208 * (u : K)⁻¹ ^ 5 - 169 * (u : K)⁻¹ ^ 7 - 126 * (u : K)⁻¹ ^ 9 - 85 * (u : K)⁻¹ ^ 11 - 52 * (u : K)⁻¹ ^ 13 - 28 * (u : K)⁻¹ ^ 15 - 13 * (u : K)⁻¹ ^ 17 - 5 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 18 + 5 * (u : K) ^ 16 + 12 * (u : K) ^ 14 + 22 * (u : K) ^ 12 + 34 * (u : K) ^ 10 + 44 * (u : K) ^ 8 + 50 * (u : K) ^ 6 + 51 * (u : K) ^ 4 + 46 * (u : K) ^ 2 + 38 + 27 * (u : K)⁻¹ ^ 2 + 17 * (u : K)⁻¹ ^ 4 + 9 * (u : K)⁻¹ ^ 6 + 4 * (u : K)⁻¹ ^ 8 + (u : K)⁻¹ ^ 10] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_13 u hd, rS1 u]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

theorem h59_wq_15 : (rep u (wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-1 : ℤ))).1 =
    !![-(u : K) ^ 19 - 6 * (u : K) ^ 17 - 18 * (u : K) ^ 15 - 40 * (u : K) ^ 13 - 74 * (u : K) ^ 11 - 118 * (u : K) ^ 9 - 167 * (u : K) ^ 7 - 214 * (u : K) ^ 5 - 251 * (u : K) ^ 3 - 271 * (u : K) - 271 * (u : K)⁻¹ - 252 * (u : K)⁻¹ ^ 3 - 217 * (u : K)⁻¹ ^ 5 - 173 * (u : K)⁻¹ ^ 7 - 127 * (u : K)⁻¹ ^ 9 - 85 * (u : K)⁻¹ ^ 11 - 52 * (u : K)⁻¹ ^ 13 - 28 * (u : K)⁻¹ ^ 15 - 13 * (u : K)⁻¹ ^ 17 - 5 * (u : K)⁻¹ ^ 19 - (u : K)⁻¹ ^ 21,
      (u : K) ^ 22 + 6 * (u : K) ^ 20 + 18 * (u : K) ^ 18 + 40 * (u : K) ^ 16 + 74 * (u : K) ^ 14 + 119 * (u : K) ^ 12 + 171 * (u : K) ^ 10 + 223 * (u : K) ^ 8 + 268 * (u : K) ^ 6 + 298 * (u : K) ^ 4 + 309 * (u : K) ^ 2 + 298 + 269 * (u : K)⁻¹ ^ 2 + 226 * (u : K)⁻¹ ^ 4 + 177 * (u : K)⁻¹ ^ 6 + 128 * (u : K)⁻¹ ^ 8 + 85 * (u : K)⁻¹ ^ 10 + 52 * (u : K)⁻¹ ^ 12 + 28 * (u : K)⁻¹ ^ 14 + 13 * (u : K)⁻¹ ^ 16 + 5 * (u : K)⁻¹ ^ 18 + (u : K)⁻¹ ^ 20;
      -(u : K) ^ 16 - 6 * (u : K) ^ 14 - 18 * (u : K) ^ 12 - 40 * (u : K) ^ 10 - 74 * (u : K) ^ 8 - 117 * (u : K) ^ 6 - 163 * (u : K) ^ 4 - 205 * (u : K) ^ 2 - 234 - 245 * (u : K)⁻¹ ^ 2 - 235 * (u : K)⁻¹ ^ 4 - 208 * (u : K)⁻¹ ^ 6 - 169 * (u : K)⁻¹ ^ 8 - 126 * (u : K)⁻¹ ^ 10 - 85 * (u : K)⁻¹ ^ 12 - 52 * (u : K)⁻¹ ^ 14 - 28 * (u : K)⁻¹ ^ 16 - 13 * (u : K)⁻¹ ^ 18 - 5 * (u : K)⁻¹ ^ 20 - (u : K)⁻¹ ^ 22,
      (u : K) ^ 19 + 6 * (u : K) ^ 17 + 18 * (u : K) ^ 15 + 40 * (u : K) ^ 13 + 74 * (u : K) ^ 11 + 118 * (u : K) ^ 9 + 167 * (u : K) ^ 7 + 214 * (u : K) ^ 5 + 251 * (u : K) ^ 3 + 272 * (u : K) + 272 * (u : K)⁻¹ + 252 * (u : K)⁻¹ ^ 3 + 217 * (u : K)⁻¹ ^ 5 + 173 * (u : K)⁻¹ ^ 7 + 127 * (u : K)⁻¹ ^ 9 + 85 * (u : K)⁻¹ ^ 11 + 52 * (u : K)⁻¹ ^ 13 + 28 * (u : K)⁻¹ ^ 15 + 13 * (u : K)⁻¹ ^ 17 + 5 * (u : K)⁻¹ ^ 19 + (u : K)⁻¹ ^ 21] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_mul, h59_wq_14 u hd, rT_m1 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)

omit hd

end Field

section Hearts
variable {K : Type*} [Field K]

/-- Cœur `h23` : le mot `g₁`. -/
def h23G1 : Word := wS * wT ^ (-8 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (2 : ℤ)

/-- Cœur `h23` : le mot `g₂`. -/
def h23G2 : Word := wS * wT ^ (-8 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (1 : ℤ)

/-- Cœur `h23` : le mot `P`. -/
def h23P : Word := wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS

/-- Cœur `h23` : le mot `P'`. -/
def h23Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 2/3 en `u = 1`. -/
def h23X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 6 + 1 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 5 + (u : K)⁻¹ ^ 5;
      0,
      (u : K) ^ 4 + 1 + (u : K)⁻¹ ^ 6]

/-- Cœur `h12` : le mot `g₁`. -/
def h12G1 : Word := wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (3 : ℤ)

/-- Cœur `h12` : le mot `g₂`. -/
def h12G2 : Word := wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS

/-- Cœur `h12` : le mot `P`. -/
def h12P : Word := wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- Cœur `h12` : le mot `P'`. -/
def h12Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 2/4 en `u = 1`. -/
def h12X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 6 + (u : K) ^ 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 5 + (u : K)⁻¹ ^ 5;
      0,
      (u : K) ^ 4 + (u : K) ^ 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 6]

/-- Cœur `h67` : le mot `g₁`. -/
def h67G1 : Word := wT ^ (1 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS * wT ^ (2 : ℤ)

/-- Cœur `h67` : le mot `g₂`. -/
def h67G2 : Word := wS * wT ^ (-5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS

/-- Cœur `h67` : le mot `P`. -/
def h67P : Word := wS * wT ^ (-2 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wS * wS

/-- Cœur `h67` : le mot `P'`. -/
def h67Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 6/7 en `u = 1`. -/
def h67X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4,
      (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5;
      0,
      (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6]

/-- Cœur `h34` : le mot `g₁`. -/
def h34G1 : Word := wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ)

/-- Cœur `h34` : le mot `g₂`. -/
def h34G2 : Word := wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wS * wS

/-- Cœur `h34` : le mot `P`. -/
def h34P : Word := wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (2 : ℤ) * wS

/-- Cœur `h34` : le mot `P'`. -/
def h34Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 6/8 en `u = 1`. -/
def h34X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      0,
      (u : K) ^ 5 + (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7]

/-- Cœur `h89` : le mot `g₁`. -/
def h89G1 : Word := wS * wT ^ (-5 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS * wT ^ (1 : ℤ)

/-- Cœur `h89` : le mot `g₂`. -/
def h89G2 : Word := wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (1 : ℤ)

/-- Cœur `h89` : le mot `P`. -/
def h89P : Word := wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS * wS

/-- Cœur `h89` : le mot `P'`. -/
def h89Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 8/9 en `u = 1`. -/
def h89X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      0,
      (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8]

/-- Cœur `h89b` : le mot `g₁`. -/
def h89bG1 : Word := wT ^ (1 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wT ^ (8 : ℤ) * wS * wT ^ (5 : ℤ)

/-- Cœur `h89b` : le mot `g₂`. -/
def h89bG2 : Word := wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-7 : ℤ) * wS

/-- Cœur `h89b` : le mot `P`. -/
def h89bP : Word := wS * wT ^ (-4 : ℤ) * wS * wT ^ (-8 : ℤ) * wS * wT ^ (6 : ℤ) * wS * wT ^ (4 : ℤ) * wS * wS * wS

/-- Cœur `h89b` : le mot `P'`. -/
def h89bQ : Word := wT ^ (1 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (7 : ℤ) * wS * wS * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 8/9 en `u = 1`. -/
def h89bX (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 8 + (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6,
      (u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + (u : K) + (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7;
      0,
      (u : K) ^ 6 + (u : K) ^ 4 + (u : K) ^ 2 + 2 + (u : K)⁻¹ ^ 2 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6 + (u : K)⁻¹ ^ 8]

/-- Cœur `h59` : le mot `g₁`. -/
def h59G1 : Word := wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-4 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ)

/-- Cœur `h59` : le mot `g₂`. -/
def h59G2 : Word := wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (2 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wS * wS

/-- Cœur `h59` : le mot `P`. -/
def h59P : Word := wT ^ (1 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (3 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-7 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-1 : ℤ)

/-- Cœur `h59` : le mot `P'`. -/
def h59Q : Word := wT ^ (1 : ℤ) * wS * wT ^ (-6 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-5 : ℤ) * wS * wT ^ (-3 : ℤ) * wS * wT ^ (-2 : ℤ) * wS * wT ^ (5 : ℤ) * wS * wT ^ (-1 : ℤ)

/-- La matrice `Λ` du cœur : translation de 5/9 en `u = 1`. -/
def h59X (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=
    !![(u : K) ^ 7 + (u : K) ^ 5 + (u : K) ^ 3 + 2 * (u : K) + (u : K)⁻¹ + 2 * (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5,
      (u : K) ^ 6 + (u : K) ^ 4 + 1 + (u : K)⁻¹ ^ 4 + (u : K)⁻¹ ^ 6;
      0,
      (u : K) ^ 5 + 2 * (u : K) ^ 3 + (u : K) + 2 * (u : K)⁻¹ + (u : K)⁻¹ ^ 3 + (u : K)⁻¹ ^ 5 + (u : K)⁻¹ ^ 7]

variable (u : Kˣ)

theorem h23_T : h23X u * rT (u : K) = rT (u : K) * h23X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h23X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h12_T : h12X u * rT (u : K) = rT (u : K) * h12X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h12X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h67_T : h67X u * rT (u : K) = rT (u : K) * h67X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h67X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h34_T : h34X u * rT (u : K) = rT (u : K) * h34X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h34X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h89_T : h89X u * rT (u : K) = rT (u : K) * h89X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h89b_T : h89bX u * rT (u : K) = rT (u : K) * h89bX u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89bX, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h59_T : h59X u * rT (u : K) = rT (u : K) * h59X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;> simp [h59X, rT, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

theorem h23_seed : (rep u h23G1).1 * K0 (u : K) - (rep u h23G2).1 = h23X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h23G1 h23G2; rw [h23_w1_8 u hd, h23_w2_10 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h23X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 7/15 sur la parabolique en 17/15. -/
theorem h23_P : h23X u * (rep u h23P).1 = (rep u h23Q).1 * h23X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h23P h23Q; rw [h23_wp_11 u hd, h23_wq_11 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h23X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h12_seed : (rep u h12G1).1 * K0 (u : K) - (rep u h12G2).1 = h12X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h12G1 h12G2; rw [h12_w1_8 u hd, h12_w2_11 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h12X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 13/20 sur la parabolique en 23/20. -/
theorem h12_P : h12X u * (rep u h12P).1 = (rep u h12Q).1 * h12X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h12P h12Q; rw [h12_wp_13 u hd, h12_wq_11 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h12X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h67_seed : (rep u h67G1).1 * K0 (u : K) - (rep u h67G2).1 = h67X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h67G1 h67G2; rw [h67_w1_11 u hd, h67_w2_5 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h67X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 3/7 sur la parabolique en 9/7. -/
theorem h67_P : h67X u * (rep u h67P).1 = (rep u h67Q).1 * h67X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h67P h67Q; rw [h67_wp_11 u hd, h67_wq_11 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h67X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h34_seed : (rep u h34G1).1 * K0 (u : K) - (rep u h34G2).1 = h34X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h34G1 h34G2; rw [h34_w1_8 u hd, h34_w2_11 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h34X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 11/24 sur la parabolique en 29/24. -/
theorem h34_P : h34X u * (rep u h34P).1 = (rep u h34Q).1 * h34X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h34P h34Q; rw [h34_wp_11 u hd, h34_wq_13 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h34X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h89_seed : (rep u h89G1).1 * K0 (u : K) - (rep u h89G2).1 = h89X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h89G1 h89G2; rw [h89_w1_10 u hd, h89_w2_8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 7/27 sur la parabolique en 31/27. -/
theorem h89_P : h89X u * (rep u h89P).1 = (rep u h89Q).1 * h89X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h89P h89Q; rw [h89_wp_11 u hd, h89_wq_13 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h89b_seed : (rep u h89bG1).1 * K0 (u : K) - (rep u h89bG2).1 = h89bX u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h89bG1 h89bG2; rw [h89b_w1_7 u hd, h89b_w2_8 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89bX, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 7/27 sur la parabolique en 31/27. -/
theorem h89b_P : h89bX u * (rep u h89bP).1 = (rep u h89bQ).1 * h89bX u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h89bP h89bQ; rw [h89b_wp_11 u hd, h89b_wq_13 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h89bX, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem h59_seed : (rep u h59G1).1 * K0 (u : K) - (rep u h59G2).1 = h59X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h59G1 h59G2; rw [h59_w1_14 u hd, h59_w2_17 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h59X, K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `Λ` transporte la parabolique en 28/45 sur la parabolique en 53/45. -/
theorem h59_P : h59X u * (rep u h59P).1 = (rep u h59Q).1 * h59X u := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  unfold h59P h59Q; rw [h59_wp_15 u hd, h59_wq_15 u hd]
  ext i j; fin_cases i <;> fin_cases j <;> simp [h59X, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

end Hearts

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- **Cœur h23** (écart 3, pas 2/3). Paire de départ : le nœud 445/(−57) et la fraction 54/445.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h23_laurent {g g' : Word} (hA : AdmG [(h23P, h23Q)] 1 1 g g') :
    J (g'⁻¹ * h23G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h23G2 * g) := by
  refine seed_laurent h23G1 h23G2 (h23X uK) (h23X uK 0 0) [(h23P, h23Q)] 1 1 (h23_seed uK dK) (h23_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h23_P uK dK
  · ext i; fin_cases i <;> simp [h23X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(57, 445)` et `(54, 445)`. -/
theorem h23_start : (m (h23G1 * (wS * wT))).1 0 0 = 57 ∧ (m (h23G1 * (wS * wT))).1 1 0 = 445 ∧
    (m h23G2).1 0 0 = 54 ∧ (m h23G2).1 1 0 = 445 := by
  unfold h23G1 h23G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h12** (écart 4, pas 2/4). Paire de départ : le nœud 395/(−58) et la fraction 54/395.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h12_laurent {g g' : Word} (hA : AdmG [(h12P, h12Q)] 1 1 g g') :
    J (g'⁻¹ * h12G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h12G2 * g) := by
  refine seed_laurent h12G1 h12G2 (h12X uK) (h12X uK 0 0) [(h12P, h12Q)] 1 1 (h12_seed uK dK) (h12_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h12_P uK dK
  · ext i; fin_cases i <;> simp [h12X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(58, 395)` et `(54, 395)`. -/
theorem h12_start : (m (h12G1 * (wS * wT))).1 0 0 = 58 ∧ (m (h12G1 * (wS * wT))).1 1 0 = 395 ∧
    (m h12G2).1 0 0 = 54 ∧ (m h12G2).1 1 0 = 395 := by
  unfold h12G1 h12G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h67** (écart 7, pas 6/7). Paire de départ : le nœud 19/(−11) et la fraction 4/19.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h67_laurent {g g' : Word} (hA : AdmG [(h67P, h67Q)] 1 1 g g') :
    J (g'⁻¹ * h67G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h67G2 * g) := by
  refine seed_laurent h67G1 h67G2 (h67X uK) (h67X uK 0 0) [(h67P, h67Q)] 1 1 (h67_seed uK dK) (h67_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h67_P uK dK
  · ext i; fin_cases i <;> simp [h67X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(11, 19)` et `(4, 19)`. -/
theorem h67_start : (m (h67G1 * (wS * wT))).1 0 0 = 11 ∧ (m (h67G1 * (wS * wT))).1 1 0 = 19 ∧
    (m h67G2).1 0 0 = 4 ∧ (m h67G2).1 1 0 = 19 := by
  unfold h67G1 h67G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h34** (écart 8, pas 6/8). Paire de départ : le nœud 155/(−32) et la fraction 24/155.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h34_laurent {g g' : Word} (hA : AdmG [(h34P, h34Q)] 1 1 g g') :
    J (g'⁻¹ * h34G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h34G2 * g) := by
  refine seed_laurent h34G1 h34G2 (h34X uK) (h34X uK 0 0) [(h34P, h34Q)] 1 1 (h34_seed uK dK) (h34_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h34_P uK dK
  · ext i; fin_cases i <;> simp [h34X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(32, 155)` et `(24, 155)`. -/
theorem h34_start : (m (h34G1 * (wS * wT))).1 0 0 = 32 ∧ (m (h34G1 * (wS * wT))).1 1 0 = 155 ∧
    (m h34G2).1 0 0 = 24 ∧ (m h34G2).1 1 0 = 155 := by
  unfold h34G1 h34G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h89** (écart 9, pas 8/9). Paire de départ : le nœud 151/(−31) et la fraction 22/151.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h89_laurent {g g' : Word} (hA : AdmG [(h89P, h89Q)] 1 1 g g') :
    J (g'⁻¹ * h89G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h89G2 * g) := by
  refine seed_laurent h89G1 h89G2 (h89X uK) (h89X uK 0 0) [(h89P, h89Q)] 1 1 (h89_seed uK dK) (h89_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h89_P uK dK
  · ext i; fin_cases i <;> simp [h89X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(31, 151)` et `(22, 151)`. -/
theorem h89_start : (m (h89G1 * (wS * wT))).1 0 0 = 31 ∧ (m (h89G1 * (wS * wT))).1 1 0 = 151 ∧
    (m h89G2).1 0 0 = 22 ∧ (m h89G2).1 1 0 = 151 := by
  unfold h89G1 h89G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h89b** (écart 9, pas 8/9). Paire de départ : le nœud 151/(−112) et la fraction 103/151.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h89b_laurent {g g' : Word} (hA : AdmG [(h89bP, h89bQ)] 1 1 g g') :
    J (g'⁻¹ * h89bG1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h89bG2 * g) := by
  refine seed_laurent h89bG1 h89bG2 (h89bX uK) (h89bX uK 0 0) [(h89bP, h89bQ)] 1 1 (h89b_seed uK dK) (h89b_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h89b_P uK dK
  · ext i; fin_cases i <;> simp [h89bX, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(112, 151)` et `(103, 151)`. -/
theorem h89b_start : (m (h89bG1 * (wS * wT))).1 0 0 = 112 ∧ (m (h89bG1 * (wS * wT))).1 1 0 = 151 ∧
    (m h89bG2).1 0 0 = 103 ∧ (m h89bG2).1 1 0 = 151 := by
  unfold h89bG1 h89bG2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- **Cœur h59** (écart 9, pas 5/9). Paire de départ : le nœud 4045/(−718) et la fraction 709/4045.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem h59_laurent {g g' : Word} (hA : AdmG [(h59P, h59Q)] 1 1 g g') :
    J (g'⁻¹ * h59G1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * h59G2 * g) := by
  refine seed_laurent h59G1 h59G2 (h59X uK) (h59X uK 0 0) [(h59P, h59Q)] 1 1 (h59_seed uK dK) (h59_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact h59_P uK dK
  · ext i; fin_cases i <;> simp [h59X, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(718, 4045)` et `(709, 4045)`. -/
theorem h59_start : (m (h59G1 * (wS * wT))).1 0 0 = 718 ∧ (m (h59G1 * (wS * wT))).1 1 0 = 4045 ∧
    (m h59G2).1 0 0 = 709 ∧ (m h59G2).1 1 0 = 4045 := by
  unfold h59G1 h59G2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

end NewHearts
end Obstruction

#print axioms Obstruction.NewHearts.h23_laurent
#print axioms Obstruction.NewHearts.h23_start
#print axioms Obstruction.NewHearts.h12_laurent
#print axioms Obstruction.NewHearts.h12_start
#print axioms Obstruction.NewHearts.h67_laurent
#print axioms Obstruction.NewHearts.h67_start
#print axioms Obstruction.NewHearts.h34_laurent
#print axioms Obstruction.NewHearts.h34_start
#print axioms Obstruction.NewHearts.h89_laurent
#print axioms Obstruction.NewHearts.h89_start
#print axioms Obstruction.NewHearts.h89b_laurent
#print axioms Obstruction.NewHearts.h89b_start
#print axioms Obstruction.NewHearts.h59_laurent
#print axioms Obstruction.NewHearts.h59_start
