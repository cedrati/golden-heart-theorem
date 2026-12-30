/-
Le pont avec le groupe des tresses `B₃` (agent B3).

La représentation de Burau réduite de `B₃` est `ψ(σ₁) = (-t, 1 ; 0, 1)`, `ψ(σ₂) = (1, 0 ; t, -t)`.
Notre représentation `ρ_u` en est une forme, au point `t = -u²` (et non `t = u²`) :
avec `σ₁ ↦ T`, `σ₂ ↦ S T S⁻¹` et `D = diag(1, u⁻¹)`,

* `burau_T` : **`ρ(T) = u⁻¹ • D ψ(σ₁) D⁻¹`** au point `t = -u²` ;
* `burau_STS` : **`ρ(S T S⁻¹) = u⁻¹ • D ψ(σ₂) D⁻¹`** au point `t = -u²` ;
* `psi_braid`, `rho_braid` : la relation de tresse `σ₁σ₂σ₁ = σ₂σ₁σ₂`, pour `ψ` et pour `ρ` ;
* `rho_Delta` : l'élément de Garside `Δ = σ₁σ₂σ₁` va sur `ρ(S)⁻¹` ;
* `K0_sq` : **`K₀² = N₆ • 1`**, avec `N₆ = u² - 1 + u⁻²`.
-/
import Mirror
namespace Obstruction
namespace Burau
open Matrix Golden F3 Heart

section Field
variable {K : Type*} [Field K] (u : Kˣ)

/-- Burau réduite, générateur `σ₁`. -/
def psi1 (t : K) : Matrix (Fin 2) (Fin 2) K := !![-t, 1; 0, 1]
/-- Burau réduite, générateur `σ₂`. -/
def psi2 (t : K) : Matrix (Fin 2) (Fin 2) K := !![1, 0; t, -t]

/-- La relation de tresse pour la représentation de Burau réduite. -/
theorem psi_braid (t : K) : psi1 t * psi2 t * psi1 t = psi2 t * psi1 t * psi2 t := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [psi1, psi2, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- `D = diag(1, u⁻¹)` et son inverse. -/
def Dm : Matrix (Fin 2) (Fin 2) K := !![1, 0; 0, (u : K)⁻¹]
def Di : Matrix (Fin 2) (Fin 2) K := !![1, 0; 0, (u : K)]

/-- `ρ(T)` est la Burau de `σ₁` au point `t = -u²`. -/
theorem burau_T :
    (rep u wT).1 = (u : K)⁻¹ • (Dm u * psi1 (-(u : K) ^ 2) * Di u) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_T, repT_val]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rT, Dm, Di, psi1, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp

/-- `ρ(S T S⁻¹)` est la Burau de `σ₂` au point `t = -u²`. -/
theorem burau_STS :
    (rep u (wS * wT * wS⁻¹)).1 = (u : K)⁻¹ • (Dm u * psi2 (-(u : K) ^ 2) * Di u) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S, rep_T,
    repT_val, repS_val, rep_SinvK]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rT, rS, Dm, Di, psi2, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp

/-- La relation de tresse pour `ρ`, avec `σ₁ ↦ T` et `σ₂ ↦ S T S⁻¹`. -/
theorem rho_braid :
    (rep u (wT * (wS * wT * wS⁻¹) * wT)).1 = (rep u ((wS * wT * wS⁻¹) * wT * (wS * wT * wS⁻¹))).1 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  simp only [map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S, rep_T, repT_val, repS_val, rep_SinvK]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- L'élément de Garside `Δ = σ₁σ₂σ₁` va sur `ρ(S)⁻¹`. -/
theorem rho_Delta : (rep u (wT * (wS * wT * wS⁻¹) * wT)).1 = (rep u wS⁻¹).1 := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  simp only [map_mul, Matrix.SpecialLinearGroup.coe_mul, rep_S, rep_T, repT_val, repS_val, rep_SinvK]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rT, rS, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- `K₀² = N₆ • 1`, avec `N₆ = u² - 1 + u⁻²` (en `t = -u²`, `N₆ = Φ₃(t)/(-t)`). -/
theorem K0_sq :
    K0 (u : K) * K0 (u : K) = ((u : K) ^ 2 - 1 + (u : K)⁻¹ ^ 2) • (1 : Matrix (Fin 2) (Fin 2) K) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [K0, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

end Field
end Burau
end Obstruction

#print axioms Obstruction.Burau.burau_T
#print axioms Obstruction.Burau.burau_STS
#print axioms Obstruction.Burau.rho_braid
#print axioms Obstruction.Burau.rho_Delta
#print axioms Obstruction.Burau.K0_sq
#print axioms Obstruction.Burau.psi_braid
