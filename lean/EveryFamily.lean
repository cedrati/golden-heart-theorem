/-
Résultat final : deux tables de coïncidences, et la preuve que chacune est le premier terme d'une famille infinie.
Lean refait tous les calculs. Ce que Lean ne dit pas : que les tables sont complètes (cela vient des recherches calculées).
-/
import Below3000_1
import Below3000_2
import Below3000_3
import Below3000_4
import Below30000_1
import Below30000_2
import Below30000_3
import Below30000_4
namespace Obstruction
namespace Census

theorem families {t : List Dat} (h : t.all good = true) : ∀ D ∈ t, HasFamily D.s D.a D.b :=
  fun D hD => family_of_good D (List.all_eq_true.mp h D hD)
/-- Les triplets `(s, a, b)` d'une table, rangés dans l'ordre strict (donc sans répétition). -/
def lt3 (x y : Dat) : Bool := decide (x.s < y.s ∨ (x.s = y.s ∧ (x.a < y.a ∨ (x.a = y.a ∧ x.b < y.b))))
def sorted : List Dat → Bool
  | x :: y :: l => lt3 x y && sorted (y :: l)
  | _ => true

/-- Table 1 : 767 coïncidences de dénominateur `s < 3000`. -/
def table3000 : List Dat := Below3000_.part1 ++ Below3000_.part2 ++ Below3000_.part3 ++ Below3000_.part4
theorem table3000_length : table3000.length = 767 := by decide +kernel
theorem table3000_sorted : sorted table3000 = true := by decide +kernel
theorem table3000_bounds : ∀ D ∈ table3000, 0 < D.s ∧ D.s < 3000 := by decide +kernel
theorem table3000_good : table3000.all good = true := by
  simp only [table3000, List.all_append, Bool.and_true, Below3000_.part1_good, Below3000_.part2_good, Below3000_.part3_good, Below3000_.part4_good]
/-- **Chaque coïncidence de la table est le premier terme d'une famille infinie de coïncidences exactes.** -/
theorem table3000_families : ∀ D ∈ table3000, HasFamily D.s D.a D.b := families table3000_good

/-- Table 2 : 741 coïncidences avec `s < 30000` et `a − b` entre 3 et 9. -/
def table30000 : List Dat := Below30000_.part1 ++ Below30000_.part2 ++ Below30000_.part3 ++ Below30000_.part4
theorem table30000_length : table30000.length = 741 := by decide +kernel
theorem table30000_sorted : sorted table30000 = true := by decide +kernel
theorem table30000_bounds : ∀ D ∈ table30000, 0 < D.s ∧ D.s < 30000 ∧ 3 ≤ D.a - D.b ∧ D.a - D.b ≤ 9 := by decide +kernel
theorem table30000_good : table30000.all good = true := by
  simp only [table30000, List.all_append, Bool.and_true, Below30000_.part1_good, Below30000_.part2_good, Below30000_.part3_good, Below30000_.part4_good]
/-- **Chaque coïncidence de la table est le premier terme d'une famille infinie de coïncidences exactes.** -/
theorem table30000_families : ∀ D ∈ table30000, HasFamily D.s D.a D.b := families table30000_good

end Census
end Obstruction

#print axioms Obstruction.Census.table3000_families
#print axioms Obstruction.Census.table3000_length
#print axioms Obstruction.Census.table3000_sorted
#print axioms Obstruction.Census.table3000_bounds
#print axioms Obstruction.Census.table30000_families
#print axioms Obstruction.Census.table30000_length
#print axioms Obstruction.Census.table30000_sorted
#print axioms Obstruction.Census.table30000_bounds
