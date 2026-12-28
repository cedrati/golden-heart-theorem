/- Note 59 : l'entrelaceur explicite Λ(c,c') et le critère J·J̄.
Les matrices g, g' (déterminant 1) jouent le rôle de ρ(g), ρ(g'), avec g·∞ = c, g'·∞ = c'.
P = g T g⁻¹, P' = g' T g'⁻¹. Jb = δA + C est J̄ (voir `jbar_eq`), J = C - δD, Σ = C. -/
import Golden
namespace Obstruction
namespace LambdaCriterion
open Matrix Golden
section Field
variable {K : Type*} [Field K]

/-- `J̄(g) = δA + C`. -/
def jb (d : K) (g : Matrix (Fin 2) (Fin 2) K) : K := d * g 0 0 + g 1 0
/-- `J(g) = C - δD`. -/
def jj (d : K) (g : Matrix (Fin 2) (Fin 2) K) : K := g 1 0 - d * g 1 1

/-- `Λ` : valeurs propres `J̄(g')Σ(g)` sur `e₁` et `J̄(g)Σ(g')` sur `w₋ = (1,-δ)`. -/
def Lam (d : K) (g g' : Matrix (Fin 2) (Fin 2) K) : Matrix (Fin 2) (Fin 2) K :=
  !![jb d g' * g 1 0, (jb d g' * g 1 0 - jb d g * g' 1 0) / d; 0, jb d g * g' 1 0]

theorem Lam_det (d : K) (g g' : Matrix (Fin 2) (Fin 2) K) :
    (Lam d g g').det = jb d g' * g 1 0 * (jb d g * g' 1 0) := by simp [Lam, det_fin_two]

/-- `Λ` commute à `ρ(T)`. -/
theorem Lam_T (u : K) (hd : u - u⁻¹ ≠ 0) (g g' : Matrix (Fin 2) (Fin 2) K) :
    Lam (u - u⁻¹) g g' * !![u, 1; 0, u⁻¹] = !![u, 1; 0, u⁻¹] * Lam (u - u⁻¹) g g' := by
  unfold Lam
  generalize jb (u - u⁻¹) g' * g 1 0 = α
  generalize jb (u - u⁻¹) g * g' 1 0 = β
  have hx : (α - β) / (u - u⁻¹) * (u - u⁻¹) = α - β := div_mul_cancel₀ _ hd
  generalize (α - β) / (u - u⁻¹) = x at hx ⊢
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  · ring
  · linear_combination -hx
  · ring

/-- **Défaut d'entrelacement** : `Λ P - P' Λ = (J J̄(g) - J J̄(g')) • (matrice de rang 1)`. -/
theorem defect (u : K) (hu : u ≠ 0) (hd : u - u⁻¹ ≠ 0) (A B C D a b c e : K)
    (h : A * D - B * C = 1) (h' : a * e - b * c = 1) (hC : C ≠ 0) (hc : c ≠ 0) :
    Lam (u - u⁻¹) !![A, B; C, D] !![a, b; c, e] * (!![A, B; C, D] * !![u, 1; 0, u⁻¹] * !![D, -B; -C, A])
      - (!![a, b; c, e] * !![u, 1; 0, u⁻¹] * !![e, -b; -c, a]) * Lam (u - u⁻¹) !![A, B; C, D] !![a, b; c, e]
      = ((C - (u - u⁻¹) * D) * ((u - u⁻¹) * A + C) - (c - (u - u⁻¹) * e) * ((u - u⁻¹) * a + c)) •
          !![-(C * a), A * a; -(C * c), A * c] := by
  have hd2 : u ^ 2 - 1 ≠ 0 := by
    intro h; apply hd; field_simp; linear_combination h
  have hB : B = (A * D - 1) / C := by field_simp; linear_combination -h
  have hb : b = (a * e - 1) / c := by field_simp; linear_combination -h'
  subst hB; subst hb
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [Lam, jb, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- **Critère.** `Λ` entrelace `P` et `P'` si et seulement si `J J̄ (g) = J J̄ (g')`. -/
theorem criterion (u : K) (hu : u ≠ 0) (hd : u - u⁻¹ ≠ 0) (A B C D a b c e : K)
    (h : A * D - B * C = 1) (h' : a * e - b * c = 1) (hC : C ≠ 0) (hc : c ≠ 0) :
    Lam (u - u⁻¹) !![A, B; C, D] !![a, b; c, e] * (!![A, B; C, D] * !![u, 1; 0, u⁻¹] * !![D, -B; -C, A])
      = (!![a, b; c, e] * !![u, 1; 0, u⁻¹] * !![e, -b; -c, a]) * Lam (u - u⁻¹) !![A, B; C, D] !![a, b; c, e]
      ↔ (C - (u - u⁻¹) * D) * ((u - u⁻¹) * A + C) = (c - (u - u⁻¹) * e) * ((u - u⁻¹) * a + c) := by
  rw [← sub_eq_zero, defect u hu hd A B C D a b c e h h' hC hc]
  constructor
  · intro H
    have H1 := congrFun (congrFun H 1) 0
    simp at H1
    rcases H1 with H1 | H1
    · linear_combination H1
    · exact absurd H1 (by simp [hC, hc])
  · intro H; rw [H, sub_self, zero_smul]

/-- `tr(T P) = 2 - J J̄`. -/
theorem trace_TP (u : K) (hu : u ≠ 0) (A B C D : K) (h : A * D - B * C = 1) :
    (!![u, 1; 0, u⁻¹] * (!![A, B; C, D] * !![u, 1; 0, u⁻¹] * !![D, -B; -C, A])).trace
      = 2 - (C - (u - u⁻¹) * D) * ((u - u⁻¹) * A + C) := by
  simp [Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp
  linear_combination (2 * u ^ 2) * h

/-- **Nécessité générale** : si une matrice inversible `M` quelconque commute à `T` et entrelace `P` et `P'`,
alors `J J̄ (g) = J J̄ (g')`. -/
theorem necessary (u : K) (hu : u ≠ 0) (A B C D a b c e : K)
    (h : A * D - B * C = 1) (h' : a * e - b * c = 1) (M N : Matrix (Fin 2) (Fin 2) K) (hN : N * M = 1)
    (hT : M * !![u, 1; 0, u⁻¹] = !![u, 1; 0, u⁻¹] * M)
    (hP : M * (!![A, B; C, D] * !![u, 1; 0, u⁻¹] * !![D, -B; -C, A])
      = (!![a, b; c, e] * !![u, 1; 0, u⁻¹] * !![e, -b; -c, a]) * M) :
    (C - (u - u⁻¹) * D) * ((u - u⁻¹) * A + C) = (c - (u - u⁻¹) * e) * ((u - u⁻¹) * a + c) := by
  have t1 := trace_TP u hu A B C D h
  have t2 := trace_TP u hu a b c e h'
  generalize !![A, B; C, D] * !![u, 1; 0, u⁻¹] * !![D, -B; -C, A] = P at hP t1
  generalize !![a, b; c, e] * !![u, 1; 0, u⁻¹] * !![e, -b; -c, a] = P' at hP t2
  generalize !![u, 1; 0, u⁻¹] = Tm at hT t1 t2
  have key : (Tm * P).trace = (Tm * P').trace := by
    have e1 : M * (Tm * P) = (Tm * P') * M := by
      rw [← Matrix.mul_assoc, hT, Matrix.mul_assoc, hP, Matrix.mul_assoc]
    calc (Tm * P).trace = (N * M * (Tm * P)).trace := by rw [hN, Matrix.one_mul]
      _ = (N * (Tm * P' * M)).trace := by rw [Matrix.mul_assoc, e1]
      _ = (Tm * P' * M * N).trace := Matrix.trace_mul_comm _ _
      _ = (Tm * P').trace := by rw [Matrix.mul_assoc, mul_eq_one_comm.mp hN, Matrix.mul_one]
  rw [t1, t2] at key
  linear_combination -key

end Field

theorem bar_V' : NoteA.bar ((uL⁻¹ : (LaurentPolynomial ℤ)ˣ) : LaurentPolynomial ℤ) = (uL : LaurentPolynomial ℤ) := by
  have h : NoteA.bar (uL : LaurentPolynomial ℤ) * NoteA.bar ((uL⁻¹ : (LaurentPolynomial ℤ)ˣ) : LaurentPolynomial ℤ) = 1 := by
    rw [← map_mul, Units.mul_inv, map_one]
  rw [NoteA.bar_U] at h
  calc _ = (uL : LaurentPolynomial ℤ) * (((uL⁻¹ : (LaurentPolynomial ℤ)ˣ) : LaurentPolynomial ℤ) * NoteA.bar ((uL⁻¹ : (LaurentPolynomial ℤ)ˣ) : LaurentPolynomial ℤ)) := by
        rw [← mul_assoc, Units.mul_inv, one_mul]
    _ = _ := by rw [h, mul_one]

/-- `J̄ = C + δA` dans `ℤ[u,u⁻¹]` : le facteur `jb` est bien le polynôme `J` en `u⁻¹` (miroir). -/
theorem jbar_eq (w : Word) :
    NoteA.bar (J w) = (rep uL w).1 1 0 + ((uL : LaurentPolynomial ℤ) - ((uL⁻¹ : (LaurentPolynomial ℤ)ˣ) : LaurentPolynomial ℤ)) * (rep uL w).1 0 0 := by
  have h := Sig_bar w
  have hD := NoteA.map_rep uL NoteA.bar uL⁻¹ NoteA.bar_U w 1 1
  rw [J_eq]
  unfold Sig at h
  simp only [map_add, map_mul, map_sub, NoteA.bar_U, bar_V', hD]
  linear_combination h

/-- `J`, `J̄` et `Σ` ne sont pas nuls dès que le dénominateur `s = (m w)₁₀` n'est pas nul (valeur en `u = 1`) :
la matrice `Λ` est donc inversible sur le corps des fractions. -/
theorem nonzero (w : Word) (h : (m w).1 1 0 ≠ 0) :
    J w ≠ 0 ∧ NoteA.bar (J w) ≠ 0 ∧ Sig w ≠ 0 := by
  have hJ : J w ≠ 0 := by
    intro h0; have := NoteA.evL_J w; rw [h0, map_zero] at this; exact h this.symm
  refine ⟨hJ, ?_, ?_⟩
  · intro h0
    have hS := jbar_eq w
    rw [h0] at hS
    have := congrArg evL hS
    rw [map_zero, map_add, map_mul, map_sub, evL_u, NoteA.evL_V, ev_rep uL evL evL_u] at this
    simp at this; exact h this.symm
  · intro h0
    have : evL (Sig w) = (m w).1 1 0 := by rw [Sig, ev_rep uL evL evL_u]
    rw [h0, map_zero] at this; exact h this.symm

end LambdaCriterion
end Obstruction

#print axioms Obstruction.LambdaCriterion.criterion
#print axioms Obstruction.LambdaCriterion.necessary
#print axioms Obstruction.LambdaCriterion.trace_TP
#print axioms Obstruction.LambdaCriterion.jbar_eq
#print axioms Obstruction.LambdaCriterion.Lam_T
#print axioms Obstruction.LambdaCriterion.nonzero
