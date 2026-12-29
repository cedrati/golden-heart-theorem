/-
Exclure un ADN : deux certificats.

`M = ρ(h)K₀ − 1` est la matrice de l'ADN `h`. Un certificat est un point où l'on évalue les polynômes de Laurent.
* `sterile_zero` : un point `f` d'un corps muni d'un miroir `σ` (`f(p̄) = σ(f(p))`), avec `f(u − u⁻¹) ≠ 0`, où `det M` s'annule
  alors que `M` ne s'annule pas. Alors aucune coïncidence n'a cet ADN.
* `sterile_norm` : un point où `det M` n'est pas une norme `σ(z) z` ; par exemple `u` sur le cercle unité et `det M` négatif.
-/
import Seeds
namespace Obstruction
namespace Sterile
open Matrix Golden F3 Heart Census Germination Palindrome Seeds

local notation "LP" => LaurentPolynomial ℤ
local notation "U" => ((uL : LP))
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

theorem ML_det (g₁ g₂ : Word) :
    (ML (g₂⁻¹ * g₁)).det = -(U - V) ^ 2 - ((rep uL (g₂⁻¹ * g₁)).1 * K0L).trace := by
  rw [← det_XL, ← G_ML, Matrix.det_mul, (rep uL g₂).2, one_mul]

theorem entry_mem (M : Matrix (Fin 2) (Fin 2) LP) (i j : Fin 2) : M i j ∈ content M := by
  apply Ideal.subset_span; fin_cases i <;> fin_cases j <;> simp

/-- **Certificat du zéro.** -/
theorem sterile_zero {k : Type*} [Field k] (σ : k →+* k) (f : LP →+* k) (hσ : ∀ p, f (NoteA.bar p) = σ (f p))
    (hd : f (U - V) ≠ 0) (h : Word) (h0 : f (ML h).det = 0) (i j : Fin 2) (hM : f (ML h i j) ≠ 0)
    (g₁ g₂ : Word) (hh : g₂⁻¹ * g₁ = h) : J (g₁ * (wS * wT)) ≠ V * Sig g₂ := by
  intro hc
  subst hh
  obtain ⟨x, y, e1, e2, e3, -⟩ := two_conditions g₁ g₂ hc
  rw [ML_det, e2, map_mul, hσ] at h0
  have hx : f x = 0 := by
    rcases mul_eq_zero.mp h0 with h | h
    · exact (map_eq_zero σ).mp h
    · exact h
  have hb : f (NoteA.bar x) = 0 := by rw [hσ, hx, map_zero]
  have hy : f y = 0 := by
    have := congrArg f e1
    rw [map_mul, map_sub f (NoteA.bar x), hx, hb, sub_zero] at this
    exact (mul_eq_zero.mp this).resolve_left hd
  have hle : content (ML (g₂⁻¹ * g₁)) ≤ RingHom.ker f := by
    rw [e3, Ideal.span_le]
    intro z hz
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hz
    rcases hz with rfl | rfl | rfl
    · exact hb
    · exact hy
    · exact hx
  exact hM (hle (entry_mem _ i j))

/-- **Certificat de la norme.** Si `f(det M)` n'est pas de la forme `σ(z) z`, aucune coïncidence n'a cet ADN.
Cas le plus utile : `u` sur le cercle unité, `σ` la conjugaison complexe, et `det M` négatif, puisque `z̄ z = |z|² ≥ 0`. -/
theorem sterile_norm {k : Type*} [Field k] (σ : k →+* k) (f : LP →+* k) (hσ : ∀ p, f (NoteA.bar p) = σ (f p)) (h : Word)
    (h0 : ∀ z : k, σ z * z ≠ f (ML h).det) (g₁ g₂ : Word) (hh : g₂⁻¹ * g₁ = h) : J (g₁ * (wS * wT)) ≠ V * Sig g₂ := by
  intro hc
  subst hh
  obtain ⟨x, y, -, e2, -, -⟩ := two_conditions g₁ g₂ hc
  exact h0 (f x) (by rw [ML_det, e2, map_mul, hσ])

end Sterile
end Obstruction

#print axioms Obstruction.Sterile.sterile_zero
#print axioms Obstruction.Sterile.sterile_norm
