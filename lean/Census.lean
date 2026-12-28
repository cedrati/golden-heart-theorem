/-
Un vérificateur, prouvé correct, pour les familles infinies de coïncidences.

Une donnée est formée de deux mots `g₁, g₂` (une coïncidence : le nœud `s/(−a)` et la fraction `b/s`) et de deux mots `p, q`.
Le programme `good` vérifie, par un calcul exact (chaque polynôme est codé dans un seul grand entier), que `X = ρ(g₁)K₀ − ρ(g₂)` a une première colonne
`(x, 0)` et que `X ρ(p) = ρ(q) X` ; et, sur les entiers, que les dénominateurs grandissent.
Le théorème `family_of_good` : si `good` répond `true`, la coïncidence est le premier terme d'une famille infinie de coïncidences
exactes, de dénominateurs strictement croissants.
-/
import Seed
namespace Obstruction
namespace Census
open Matrix Golden F3 Heart

/-! ### Polynômes en `u` : listes de coefficients entiers -/

def padd : List ℤ → List ℤ → List ℤ
  | [], m => m
  | a :: l, [] => a :: l
  | a :: l, b :: m => (a + b) :: padd l m
def pneg (l : List ℤ) : List ℤ := l.map (fun x => -x)
def psh : ℕ → List ℤ → List ℤ
  | 0, l => l
  | n + 1, l => 0 :: psh n l
def isZ (l : List ℤ) : Bool := l.all (fun x => decide (x = 0))

/-- Une matrice 2×2 de polynômes. -/
structure PM where
  a : List ℤ
  b : List ℤ
  c : List ℤ
  d : List ℤ

def one : PM := ⟨[1], [], [], [1]⟩
/-- `u ρ(T) M`. -/
def Tp (M : PM) : PM := ⟨padd (psh 2 M.a) (psh 1 M.c), padd (psh 2 M.b) (psh 1 M.d), M.c, M.d⟩
/-- `u ρ(T⁻¹) M`. -/
def Tm (M : PM) : PM := ⟨padd M.a (pneg (psh 1 M.c)), padd M.b (pneg (psh 1 M.d)), psh 2 M.c, psh 2 M.d⟩
/-- `ρ(S) M`. -/
def Sm (M : PM) : PM := ⟨pneg M.c, pneg M.d, M.a, M.b⟩
/-- `u K₀ M`. -/
def Km (M : PM) : PM :=
  ⟨padd (padd (psh 2 M.a) (pneg M.a)) (psh 1 M.c), padd (padd (psh 2 M.b) (pneg M.b)) (psh 1 M.d),
   padd (psh 1 M.a) (padd M.c (pneg (psh 2 M.c))), padd (psh 1 M.b) (padd M.d (pneg (psh 2 M.d)))⟩
def shM (n : ℕ) (M : PM) : PM := ⟨psh n M.a, psh n M.b, psh n M.c, psh n M.d⟩
def subM (M N : PM) : PM := ⟨padd M.a (pneg N.a), padd M.b (pneg N.b), padd M.c (pneg N.c), padd M.d (pneg N.d)⟩
def zM (M : PM) : Bool := isZ M.a && isZ M.b && isZ M.c && isZ M.d

def Tk : ℤ → PM → PM
  | Int.ofNat n, M => Tp^[n] M
  | Int.negSucc n, M => Tm^[n + 1] M

/-- Le mot `T^{k₀} S T^{k₁} S ⋯`. -/
def wd : List ℤ → Word
  | [] => 1
  | k :: l => wT ^ k * wS * wd l
def run : List ℤ → PM → PM
  | [], M => M
  | k :: l, M => Tk k (Sm (run l M))
def cost : List ℤ → ℕ
  | [] => 0
  | k :: l => k.natAbs + cost l

/-- Les mêmes mots, dans les matrices entières `(a, b, c, d)`. -/
def irun : List ℤ → ℤ × ℤ × ℤ × ℤ
  | [] => (1, 0, 0, 1)
  | k :: l => let r := irun l; (-r.2.2.1 + k * r.1, -r.2.2.2 + k * r.2.1, r.1, r.2.1)

/-- Une donnée : la coïncidence `(s, a, b)`, ses deux mots, et les deux paraboliques. -/
structure Dat where
  s : ℤ
  a : ℤ
  b : ℤ
  g₁ : List ℤ
  g₂ : List ℤ
  p : List ℤ
  q : List ℤ

/-- `u^(e₁+e₂+1) X`. -/
def Xof (D : Dat) : PM := subM (shM (cost D.g₂) (run D.g₁ (Km one))) (shM (cost D.g₁ + 1) (run D.g₂ one))

/-- La partie polynomiale. -/
def goodP (D : Dat) : Bool :=
  isZ (Xof D).c &&
  zM (subM (subM (shM (cost D.g₂ + cost D.q) (run D.g₁ (Km (run D.p one)))) (shM (cost D.g₁ + 1 + cost D.q) (run D.g₂ (run D.p one))))
    (shM (cost D.p) (run D.q (Xof D))))

/-- La partie entière : colonnes de départ, `(p−1)² = (q−1)² = 0`, relation entière, croissance. -/
def goodI (D : Dat) : Bool :=
  let G := irun D.g₁; let H := irun D.g₂; let P := irun D.p; let Q := irun D.q
  let n₁ := P.1 - 1; let n₂ := P.2.1; let n₃ := P.2.2.1; let n₄ := P.2.2.2 - 1
  let x := G.2.1 - H.1; let y := G.1 - H.2.1; let z := G.2.2.1 - H.2.2.2
  let m₁ := Q.1 - 1; let m₂ := Q.2.1; let m₃ := Q.2.2.1; let m₄ := Q.2.2.2 - 1
  decide (G.2.1 = D.a ∧ G.2.2.2 = D.s ∧ H.1 = D.b ∧ H.2.2.1 = D.s) &&
  decide (x * P.1 + y * P.2.2.1 = Q.1 * x ∧ x * P.2.1 + y * P.2.2.2 = Q.1 * y + Q.2.1 * z ∧
    z * P.2.2.1 = Q.2.2.1 * x ∧ z * P.2.2.2 = Q.2.2.1 * y + Q.2.2.2 * z) &&
  decide (n₁ * n₁ + n₂ * n₃ = 0 ∧ n₁ * n₂ + n₂ * n₄ = 0 ∧ n₃ * n₁ + n₄ * n₃ = 0 ∧ n₃ * n₂ + n₄ * n₄ = 0) &&
  decide (m₁ * m₁ + m₂ * m₃ = 0 ∧ m₁ * m₂ + m₂ * m₄ = 0 ∧ m₃ * m₁ + m₄ * m₃ = 0 ∧ m₃ * m₂ + m₄ * m₄ = 0) &&
  decide (0 ≤ H.2.2.1 * n₁ + H.2.2.2 * n₃ - (m₃ * H.1 + m₄ * H.2.2.1) ∧
    0 < -(m₃ * (H.1 * n₁ + H.2.1 * n₃) + m₄ * (H.2.2.1 * n₁ + H.2.2.2 * n₃)))



/-! ### La valeur d'une liste -/
section Ring
variable {K : Type*} [CommRing K]

def ev (v : K) : List ℤ → K
  | [] => 0
  | a :: l => (a : K) + v * ev v l
theorem ev_padd (v : K) : ∀ l m : List ℤ, ev v (padd l m) = ev v l + ev v m
  | [], m => by simp [padd, ev]
  | a :: l, [] => by simp [padd, ev]
  | a :: l, b :: m => by simp only [padd, ev, ev_padd v l m, Int.cast_add]; ring
theorem ev_pneg (v : K) : ∀ l : List ℤ, ev v (pneg l) = -ev v l
  | [] => by simp [pneg, ev]
  | a :: l => by
    have h : ev v (pneg (a :: l)) = ((-a : ℤ) : K) + v * ev v (pneg l) := rfl
    rw [h, ev_pneg v l, ev, Int.cast_neg]; ring
theorem ev_psh (v : K) : ∀ (n : ℕ) (l : List ℤ), ev v (psh n l) = v ^ n * ev v l
  | 0, l => by simp [psh]
  | n + 1, l => by simp only [psh, ev, ev_psh v n l, Int.cast_zero]; ring
theorem ev_isZ (v : K) : ∀ l : List ℤ, isZ l = true → ev v l = 0
  | [], _ => rfl
  | a :: l, h => by
    simp only [isZ, List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h
    rw [ev, h.1, ev_isZ v l h.2]; simp

end Ring

/-! ### Le codage : un polynôme dans un seul entier

Si les coefficients sont plus petits que `U`, un polynôme dont la valeur en `U` est nulle est nul (`isZ_of`). On calcule donc
avec les valeurs en `U = 2²⁵⁶`, et une borne sur les coefficients. -/

/-- Les coefficients sont bornés par `B`. -/
def bd (B : ℕ) (l : List ℤ) : Prop := ∀ x ∈ l, x.natAbs ≤ B
theorem bd_psh {B : ℕ} : ∀ (n : ℕ) {l : List ℤ}, bd B l → bd B (psh n l)
  | 0, _, h => h
  | n + 1, l, h => by
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · simp
    · exact bd_psh n h x hx
theorem bd_pneg {B : ℕ} {l : List ℤ} (h : bd B l) : bd B (pneg l) := by
  intro x hx
  obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hx
  rw [Int.natAbs_neg]; exact h y hy
theorem bd_padd {B C : ℕ} : ∀ {l m : List ℤ}, bd B l → bd C m → bd (B + C) (padd l m)
  | [], m, _, hm => fun x hx => (hm x hx).trans (Nat.le_add_left _ _)
  | a :: l, [], hl, _ => fun x hx => (hl x hx).trans (Nat.le_add_right _ _)
  | a :: l, b :: m, hl, hm => by
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact (Int.natAbs_add_le a b).trans (Nat.add_le_add (hl a (by simp)) (hm b (by simp)))
    · exact bd_padd (fun y hy => hl y (by simp [hy])) (fun y hy => hm y (by simp [hy])) x hx
theorem isZ_of {U B : ℕ} (hB : B < U) : ∀ {l : List ℤ}, bd B l → ev (U : ℤ) l = 0 → isZ l = true
  | [], _, _ => rfl
  | a :: l, h, e => by
    simp only [ev, Int.cast_id] at e
    have ha : a = 0 := by
      apply Int.eq_zero_of_abs_lt_dvd (m := (U : ℤ)) ⟨-ev (U : ℤ) l, by linear_combination e⟩
      have := h a (by simp); rw [Int.abs_eq_natAbs]; exact_mod_cast this.trans_lt hB
    have hl : ev (U : ℤ) l = 0 := by
      rw [ha, zero_add] at e
      have hU : (U : ℤ) ≠ 0 := by
        have : 0 < U := by omega
        exact_mod_cast this.ne'
      exact (mul_eq_zero.mp e).resolve_left hU
    have := isZ_of hB (fun y hy => h y (by simp [hy])) hl
    simp only [isZ, List.all_cons, Bool.and_eq_true, decide_eq_true_eq]; exact ⟨ha, this⟩

/-- Une matrice codée : quatre entiers, et une borne pour chaque ligne. -/
structure IM where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ
  x : ℕ
  y : ℕ

def ione : IM := ⟨1, 0, 0, 1, 1, 1⟩
def iTp (U : ℕ) (M : IM) : IM := ⟨U ^ 2 * M.a + U ^ 1 * M.c, U ^ 2 * M.b + U ^ 1 * M.d, M.c, M.d, M.x + M.y, M.y⟩
def iTm (U : ℕ) (M : IM) : IM := ⟨M.a + -(U ^ 1 * M.c), M.b + -(U ^ 1 * M.d), U ^ 2 * M.c, U ^ 2 * M.d, M.x + M.y, M.y⟩
def iSm (M : IM) : IM := ⟨-M.c, -M.d, M.a, M.b, M.y, M.x⟩
def iKm (U : ℕ) (M : IM) : IM :=
  ⟨U ^ 2 * M.a + -M.a + U ^ 1 * M.c, U ^ 2 * M.b + -M.b + U ^ 1 * M.d,
   U ^ 1 * M.a + (M.c + -(U ^ 2 * M.c)), U ^ 1 * M.b + (M.d + -(U ^ 2 * M.d)), M.x + M.x + M.y, M.x + (M.y + M.y)⟩
def ish (U n : ℕ) (M : IM) : IM := ⟨U ^ n * M.a, U ^ n * M.b, U ^ n * M.c, U ^ n * M.d, M.x, M.y⟩
def isub (M N : IM) : IM := ⟨M.a + -N.a, M.b + -N.b, M.c + -N.c, M.d + -N.d, M.x + N.x, M.y + N.y⟩
def iTk (U : ℕ) : ℤ → IM → IM
  | Int.ofNat n, M => (iTp U)^[n] M
  | Int.negSucc n, M => (iTm U)^[n + 1] M
def irunP (U : ℕ) : List ℤ → IM → IM
  | [], M => M
  | k :: l, M => iTk U k (iSm (irunP U l M))
def iXof (U : ℕ) (D : Dat) : IM :=
  isub (ish U (cost D.g₂) (irunP U D.g₁ (iKm U ione))) (ish U (cost D.g₁ + 1) (irunP U D.g₂ ione))
def iE (U : ℕ) (D : Dat) : IM :=
  isub (isub (ish U (cost D.g₂ + cost D.q) (irunP U D.g₁ (iKm U (irunP U D.p ione))))
    (ish U (cost D.g₁ + 1 + cost D.q) (irunP U D.g₂ (irunP U D.p ione)))) (ish U (cost D.p) (irunP U D.q (iXof U D)))

def fastP (U : ℕ) (D : Dat) : Bool :=
  decide ((iXof U D).c = 0) && decide ((iXof U D).y < U) && decide ((iE U D).a = 0) && decide ((iE U D).b = 0) &&
  decide ((iE U D).c = 0) && decide ((iE U D).d = 0) && decide ((iE U D).x < U) && decide ((iE U D).y < U)

/-- Le vérificateur complet, avec le codage dans `U = 2²⁵⁶`. -/
def good (D : Dat) : Bool := fastP (2 ^ 256) D && goodI D

/-- `I` code `M`. -/
structure Rel (U : ℕ) (M : PM) (I : IM) : Prop where
  a : ev (U : ℤ) M.a = I.a
  b : ev (U : ℤ) M.b = I.b
  c : ev (U : ℤ) M.c = I.c
  d : ev (U : ℤ) M.d = I.d
  ba : bd I.x M.a
  bb : bd I.x M.b
  bc : bd I.y M.c
  bd' : bd I.y M.d

variable {U : ℕ}
theorem rel_one : Rel U one ione := by
  constructor <;> simp [one, ione, ev, bd]
theorem rel_Tp {M I} (h : Rel U M I) : Rel U (Tp M) (iTp U I) where
  a := by simp [Tp, iTp, ev_padd, ev_psh, h.a, h.c]
  b := by simp [Tp, iTp, ev_padd, ev_psh, h.b, h.d]
  c := h.c
  d := h.d
  ba := bd_padd (bd_psh 2 h.ba) (bd_psh 1 h.bc)
  bb := bd_padd (bd_psh 2 h.bb) (bd_psh 1 h.bd')
  bc := h.bc
  bd' := h.bd'
theorem rel_Tm {M I} (h : Rel U M I) : Rel U (Tm M) (iTm U I) where
  a := by simp [Tm, iTm, ev_padd, ev_pneg, ev_psh, h.a, h.c]
  b := by simp [Tm, iTm, ev_padd, ev_pneg, ev_psh, h.b, h.d]
  c := by simp [Tm, iTm, ev_psh, h.c]
  d := by simp [Tm, iTm, ev_psh, h.d]
  ba := bd_padd h.ba (bd_pneg (bd_psh 1 h.bc))
  bb := bd_padd h.bb (bd_pneg (bd_psh 1 h.bd'))
  bc := bd_psh 2 h.bc
  bd' := bd_psh 2 h.bd'
theorem rel_Sm {M I} (h : Rel U M I) : Rel U (Sm M) (iSm I) where
  a := by simp [Sm, iSm, ev_pneg, h.c]
  b := by simp [Sm, iSm, ev_pneg, h.d]
  c := h.a
  d := h.b
  ba := bd_pneg h.bc
  bb := bd_pneg h.bd'
  bc := h.ba
  bd' := h.bb
theorem rel_Km {M I} (h : Rel U M I) : Rel U (Km M) (iKm U I) where
  a := by simp [Km, iKm, ev_padd, ev_pneg, ev_psh, h.a, h.c]
  b := by simp [Km, iKm, ev_padd, ev_pneg, ev_psh, h.b, h.d]
  c := by simp [Km, iKm, ev_padd, ev_pneg, ev_psh, h.a, h.c]
  d := by simp [Km, iKm, ev_padd, ev_pneg, ev_psh, h.b, h.d]
  ba := bd_padd (bd_padd (bd_psh 2 h.ba) (bd_pneg h.ba)) (bd_psh 1 h.bc)
  bb := bd_padd (bd_padd (bd_psh 2 h.bb) (bd_pneg h.bb)) (bd_psh 1 h.bd')
  bc := bd_padd (bd_psh 1 h.ba) (bd_padd h.bc (bd_pneg (bd_psh 2 h.bc)))
  bd' := bd_padd (bd_psh 1 h.bb) (bd_padd h.bd' (bd_pneg (bd_psh 2 h.bd')))
theorem rel_sh (n : ℕ) {M I} (h : Rel U M I) : Rel U (shM n M) (ish U n I) where
  a := by simp [shM, ish, ev_psh, h.a]
  b := by simp [shM, ish, ev_psh, h.b]
  c := by simp [shM, ish, ev_psh, h.c]
  d := by simp [shM, ish, ev_psh, h.d]
  ba := bd_psh n h.ba
  bb := bd_psh n h.bb
  bc := bd_psh n h.bc
  bd' := bd_psh n h.bd'
theorem rel_sub {M I N L} (h : Rel U M I) (k : Rel U N L) : Rel U (subM M N) (isub I L) where
  a := by simp [subM, isub, ev_padd, ev_pneg, h.a, k.a]
  b := by simp [subM, isub, ev_padd, ev_pneg, h.b, k.b]
  c := by simp [subM, isub, ev_padd, ev_pneg, h.c, k.c]
  d := by simp [subM, isub, ev_padd, ev_pneg, h.d, k.d]
  ba := bd_padd h.ba (bd_pneg k.ba)
  bb := bd_padd h.bb (bd_pneg k.bb)
  bc := bd_padd h.bc (bd_pneg k.bc)
  bd' := bd_padd h.bd' (bd_pneg k.bd')
theorem rel_iter {f : PM → PM} {g : IM → IM} (hf : ∀ {M I}, Rel U M I → Rel U (f M) (g I)) :
    ∀ (n : ℕ) {M I}, Rel U M I → Rel U (f^[n] M) (g^[n] I)
  | 0, _, _, h => h
  | n + 1, _, _, h => rel_iter hf n (hf h)
theorem rel_Tk (k : ℤ) {M I} (h : Rel U M I) : Rel U (Tk k M) (iTk U k I) := by
  cases k with
  | ofNat n => exact rel_iter rel_Tp n h
  | negSucc n => exact rel_iter rel_Tm (n + 1) h
theorem rel_run : ∀ (l : List ℤ) {M I}, Rel U M I → Rel U (run l M) (irunP U l I)
  | [], _, _, h => h
  | k :: l, _, _, h => rel_Tk k (rel_Sm (rel_run l h))
theorem rel_X (D : Dat) : Rel U (Xof D) (iXof U D) :=
  rel_sub (rel_sh _ (rel_run _ (rel_Km rel_one))) (rel_sh _ (rel_run _ rel_one))

/-- **Le codage ne trompe pas** : si le calcul sur les grands entiers réussit, l'égalité des polynômes est exacte. -/
theorem goodP_of_fast (D : Dat) (h : fastP U D = true) : goodP D = true := by
  simp only [fastP, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩, h7⟩, h8⟩ := h
  have r := rel_X (U := U) D
  have e := rel_sub (rel_sub (rel_sh (cost D.g₂ + cost D.q) (rel_run D.g₁ (rel_Km (rel_run (U := U) D.p rel_one))))
    (rel_sh (cost D.g₁ + 1 + cost D.q) (rel_run D.g₂ (rel_run D.p rel_one)))) (rel_sh (cost D.p) (rel_run D.q r))
  change Rel U _ (iE U D) at e
  simp only [goodP, zM, Bool.and_eq_true]
  exact ⟨isZ_of h2 r.bc (r.c.trans h1), ⟨⟨isZ_of h7 e.ba (e.a.trans h3), isZ_of h7 e.bb (e.b.trans h4)⟩,
    isZ_of h8 e.bc (e.c.trans h5)⟩, isZ_of h8 e.bd' (e.d.trans h6)⟩

section Field
variable {K : Type*} [Field K]

def evM (v : K) (M : PM) : Matrix (Fin 2) (Fin 2) K := !![ev v M.a, ev v M.b; ev v M.c, ev v M.d]

theorem evM_one (v : K) : evM v one = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [evM, one, ev]
theorem evM_sh (v : K) (n : ℕ) (M : PM) : evM v (shM n M) = v ^ n • evM v M := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [evM, shM, ev_psh]
theorem evM_sub (v : K) (M N : PM) : evM v (subM M N) = evM v M - evM v N := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [evM, subM, ev_padd, ev_pneg, sub_eq_add_neg]
theorem evM_z (v : K) (M : PM) (h : zM M = true) : evM v M = 0 := by
  simp only [zM, Bool.and_eq_true] at h
  ext i j; fin_cases i <;> fin_cases j <;> simp [evM, ev_isZ v _ h.1.1.1, ev_isZ v _ h.1.1.2, ev_isZ v _ h.1.2, ev_isZ v _ h.2]

variable (u : Kˣ)

theorem evM_Tp (M : PM) : evM (u : K) (Tp M) = (u : K) • ((rep u wT).1 * evM (u : K) M) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [rep_T, repT_val]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [evM, Tp, rT, ev_padd, ev_psh, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
theorem repTi : (rep u wT⁻¹).1 = !![(u : K)⁻¹, -1; 0, (u : K)] := by
  rw [map_inv, Matrix.SpecialLinearGroup.coe_inv, rep_T, repT_val]
  ext i j; fin_cases i <;> fin_cases j <;> simp [rT, Matrix.adjugate_fin_two]
theorem evM_Tm (M : PM) : evM (u : K) (Tm M) = (u : K) • ((rep u wT⁻¹).1 * evM (u : K) M) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  rw [repTi]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [evM, Tm, ev_padd, ev_pneg, ev_psh, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring
theorem evM_Sm (M : PM) : evM (u : K) (Sm M) = (rep u wS).1 * evM (u : K) M := by
  rw [rep_S, repS_val]
  ext i j; fin_cases i <;> fin_cases j <;> simp [evM, Sm, rS, ev_pneg, Matrix.mul_apply, Fin.sum_univ_two]
theorem evM_Km (M : PM) : evM (u : K) (Km M) = (u : K) • (K0 (u : K) * evM (u : K) M) := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [evM, Km, K0, ev_padd, ev_pneg, ev_psh, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

theorem evM_iter (f : PM → PM) (w : Word) (hf : ∀ M, evM (u : K) (f M) = (u : K) • ((rep u w).1 * evM (u : K) M)) :
    ∀ (n : ℕ) (M : PM), evM (u : K) (f^[n] M) = (u : K) ^ n • ((rep u (w ^ n)).1 * evM (u : K) M)
  | 0, M => by simp
  | n + 1, M => by
    rw [Function.iterate_succ_apply', hf, evM_iter f w hf n M, pow_succ' w n, rep_mul, Matrix.mul_smul, smul_smul,
      Matrix.mul_assoc, pow_succ' (u : K) n]
theorem evM_Tk (k : ℤ) (M : PM) : evM (u : K) (Tk k M) = (u : K) ^ k.natAbs • ((rep u (wT ^ k)).1 * evM (u : K) M) := by
  cases k with
  | ofNat n =>
    have h := evM_iter u Tp wT (evM_Tp u) n M
    change evM (u : K) (Tp^[n] M) = _
    simpa using h
  | negSucc n =>
    have h := evM_iter u Tm wT⁻¹ (evM_Tm u) (n + 1) M
    rw [inv_pow] at h
    simpa [Tk, zpow_negSucc] using h
theorem evM_run : ∀ (l : List ℤ) (M : PM), evM (u : K) (run l M) = (u : K) ^ cost l • ((rep u (wd l)).1 * evM (u : K) M)
  | [], M => by simp [run, cost, wd]
  | k :: l, M => by
    rw [run, evM_Tk, evM_Sm, evM_run l M, wd, cost, rep_mul, rep_mul]
    simp only [Matrix.mul_smul, smul_smul, Matrix.mul_assoc, pow_add]

/-- La matrice `X` de la donnée. -/
noncomputable def XK (D : Dat) : Matrix (Fin 2) (Fin 2) K := (rep u (wd D.g₁)).1 * K0 (u : K) - (rep u (wd D.g₂)).1

theorem evM_X (D : Dat) : evM (u : K) (Xof D) = (u : K) ^ (cost D.g₁ + cost D.g₂ + 1) • XK u D := by
  rw [Xof, evM_sub, evM_sh, evM_sh, evM_run, evM_run, evM_Km, evM_one, Matrix.mul_one, Matrix.mul_one, XK, smul_sub]
  simp only [Matrix.mul_smul, smul_smul]
  congr 2 <;> ring

theorem X_col (D : Dat) (h : goodP D = true) : XK u D *ᵥ ![1, 0] = XK u D 0 0 • ![1, 0] := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  simp only [goodP, Bool.and_eq_true] at h
  have h1 : evM (u : K) (Xof D) 1 0 = 0 := ev_isZ _ _ h.1
  rw [evM_X, Matrix.smul_apply, smul_eq_mul] at h1
  have h2 := (mul_eq_zero.mp h1).resolve_left (pow_ne_zero _ hu)
  ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two, h2]

theorem X_int (D : Dat) (h : goodP D = true) : XK u D * (rep u (wd D.p)).1 = (rep u (wd D.q)).1 * XK u D := by
  have hu : (u : K) ≠ 0 := u.ne_zero
  simp only [goodP, Bool.and_eq_true] at h
  have h1 := evM_z (u : K) _ h.2
  simp only [evM_sub, evM_sh, evM_run, evM_Km, evM_one, evM_X] at h1
  have h2 : (u : K) ^ (cost D.g₁ + cost D.g₂ + 1 + cost D.p + cost D.q) •
      (XK u D * (rep u (wd D.p)).1 - (rep u (wd D.q)).1 * XK u D) = 0 := by
    rw [← h1]
    simp only [XK, Matrix.mul_smul, Matrix.mul_one, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_assoc]
    module
  exact sub_eq_zero.mp ((smul_eq_zero.mp h2).resolve_left (pow_ne_zero _ hu))

theorem X_pow (D : Dat) (h : goodP D = true) : ∀ n : ℕ,
    XK u D * (rep u (wd D.p ^ n)).1 = (rep u (wd D.q ^ n)).1 * XK u D
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ, pow_succ, rep_mul, rep_mul, ← Matrix.mul_assoc, X_pow D h n, Matrix.mul_assoc, X_int u D h, Matrix.mul_assoc]
end Field

local notation "LP" => LaurentPolynomial ℤ
local notation "V" => (((uL⁻¹ : LPˣ) : LP))

/-- Les deux suites de mots : le nœud et la fraction. -/
def AA (D : Dat) (n : ℕ) : Word := (wd D.q ^ n)⁻¹ * wd D.g₁ * tilW (wd D.p ^ n) * (wS * wT)
def BB (D : Dat) (n : ℕ) : Word := (wd D.q ^ n)⁻¹ * wd D.g₂ * wd D.p ^ n

theorem coincidence (D : Dat) (h : goodP D = true) (n : ℕ) : J (AA D n) = V * Sig (BB D n) := by
  refine (JSig_of_vec _ _ _ (seed_vec uK (wd D.g₁) (wd D.g₂) (wd D.p ^ n) (wd D.q ^ n) (XK uK D) (XK uK D 0 0) rfl ?_)).1
  rw [Matrix.mulVec_mulVec, X_pow uK D h n, ← Matrix.mulVec_mulVec, X_col uK D h, Matrix.mulVec_smul]

/-! ### La partie entière -/

theorem mST : (m wS * m wT).1 = !![0, -1; 1, 1] := by
  rw [m_S, m_T, Matrix.SpecialLinearGroup.coe_mul]
  ext i j; fin_cases i <;> fin_cases j <;> simp [matS, matT, Matrix.mul_apply, Fin.sum_univ_two]

def toM (r : ℤ × ℤ × ℤ × ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![r.1, r.2.1; r.2.2.1, r.2.2.2]

theorem matT_z (k : ℤ) : (matT ^ k).1 = !![1, k; 0, 1] := by
  induction k with
  | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
  | succ n ih =>
    rw [zpow_add_one, Matrix.SpecialLinearGroup.coe_mul, ih]
    ext i j; fin_cases i <;> fin_cases j <;> simp [matT, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
  | pred n ih =>
    rw [zpow_sub_one, Matrix.SpecialLinearGroup.coe_mul, ih, Matrix.SpecialLinearGroup.coe_inv]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matT, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two] <;> ring

theorem m_wd : ∀ l : List ℤ, (m (wd l)).1 = toM (irun l)
  | [] => by ext i j; fin_cases i <;> fin_cases j <;> simp [wd, irun, toM]
  | k :: l => by
    rw [wd, map_mul, map_mul, map_zpow, m_S, m_T, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
      matT_z, m_wd l]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [toM, irun, matS, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- `g~ = W g W` sur les entiers. -/
theorem m_til (w : Word) : (m (tilW w)).1 * !![0, 1; 1, 0] = !![0, 1; 1, 0] * (m w).1 := by
  induction w using FreeGroup.induction_on with
  | one => simp
  | of b =>
    cases b
    · change (m (tilW wS)).1 * _ = _ * (m wS).1
      rw [tilW_S, map_inv, m_S, Matrix.SpecialLinearGroup.coe_inv]
      ext i j; fin_cases i <;> fin_cases j <;> simp [matS, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]
    · change (m (tilW wT)).1 * _ = _ * (m wT).1
      rw [tilW_T, map_mul, map_mul, map_inv, map_inv, m_S, m_T, Matrix.SpecialLinearGroup.coe_mul,
        Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_inv, Matrix.SpecialLinearGroup.coe_inv]
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [matS, matT, Matrix.mul_apply, Fin.sum_univ_two, Matrix.adjugate_fin_two]
  | inv_of b ih =>
    have e : ∀ (x : Word), (m (tilW x)).1 * !![0, 1; 1, 0] = !![0, 1; 1, 0] * (m x).1 →
        (m (tilW x⁻¹)).1 * !![0, 1; 1, 0] = !![0, 1; 1, 0] * (m x⁻¹).1 := by
      intro x hx
      have i1 : (m (tilW x⁻¹)).1 * (m (tilW x)).1 = 1 := by
        rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, ← map_mul, inv_mul_cancel, map_one, map_one]; rfl
      have i2 : (m x).1 * (m x⁻¹).1 = 1 := by
        rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, mul_inv_cancel, map_one]; rfl
      calc _ = (m (tilW x⁻¹)).1 * (!![0, 1; 1, 0] * ((m x).1 * (m x⁻¹).1)) := by rw [i2, Matrix.mul_one]
        _ = (m (tilW x⁻¹)).1 * (m (tilW x)).1 * !![0, 1; 1, 0] * (m x⁻¹).1 := by
          rw [← Matrix.mul_assoc !![0, 1; 1, 0], ← hx]; simp only [Matrix.mul_assoc]
        _ = _ := by rw [i1, Matrix.one_mul]
    exact e _ ih
  | mul x y hx hy =>
    rw [map_mul, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.mul_assoc, hy,
      ← Matrix.mul_assoc, hx, Matrix.mul_assoc]

theorem par_pow (A : Matrix (Fin 2) (Fin 2) ℤ) (h : (A - 1) * (A - 1) = 0) : ∀ n : ℕ, A ^ n = 1 + (n : ℤ) • (A - 1)
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ, par_pow A h n]
    have e : A = 1 + (A - 1) := by abel
    have h' : (1 + (n : ℤ) • (A - 1)) * A = (1 + (n : ℤ) • (A - 1)) * (1 + (A - 1)) := by rw [← e]
    rw [h', Matrix.mul_add, Matrix.mul_one, Matrix.add_mul, Matrix.one_mul, Matrix.smul_mul, h, smul_zero, add_zero]
    push_cast; rw [add_smul, one_smul]; abel
theorem par_inv (g : SLZ) (h : (g.1 - 1) * (g.1 - 1) = 0) (n : ℕ) : ((g ^ n)⁻¹).1 = 1 - (n : ℤ) • (g.1 - 1) := by
  have h1 : (g ^ n).1 = 1 + (n : ℤ) • (g.1 - 1) := by rw [Matrix.SpecialLinearGroup.coe_pow, par_pow _ h]
  have h2 : (1 - (n : ℤ) • (g.1 - 1)) * (g ^ n).1 = 1 := by
    rw [h1, Matrix.sub_mul, Matrix.one_mul, Matrix.mul_add, Matrix.mul_one, Matrix.smul_mul, Matrix.mul_smul, h]; simp
  have h3 : (g ^ n).1 * ((g ^ n)⁻¹).1 = 1 := by rw [← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel]; rfl
  calc ((g ^ n)⁻¹).1 = (1 - (n : ℤ) • (g.1 - 1)) * (g ^ n).1 * ((g ^ n)⁻¹).1 := by rw [h2, Matrix.one_mul]
    _ = _ := by rw [Matrix.mul_assoc, h3, Matrix.mul_one]

/-- `X` en `u = 1`. -/
def Xi (D : Dat) : Matrix (Fin 2) (Fin 2) ℤ := (m (wd D.g₁)).1 * !![0, 1; 1, 0] - (m (wd D.g₂)).1

/-- Le nœud et la fraction ont le même dénominateur à chaque rang. -/
theorem same_den (D : Dat) (h0 : Xi D 1 0 = 0) (h : Xi D * (m (wd D.p)).1 = (m (wd D.q)).1 * Xi D) (n : ℕ) :
    (m (AA D n)).1 1 0 = (m (BB D n)).1 1 0 := by
  have hn : ∀ n : ℕ, Xi D * (m (wd D.p ^ n)).1 = (m (wd D.q ^ n)).1 * Xi D := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, pow_succ, map_mul, map_mul, Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul,
        ← Matrix.mul_assoc, ih, Matrix.mul_assoc, h, Matrix.mul_assoc]
  have hi : (m (wd D.q ^ n)⁻¹).1 * (m (wd D.q ^ n)).1 = 1 := by
    rw [← Matrix.SpecialLinearGroup.coe_mul, ← map_mul, inv_mul_cancel, map_one]; rfl
  have k1 : (m (wd D.q ^ n)⁻¹).1 * Xi D * (m (wd D.p ^ n)).1 = Xi D := by
    rw [Matrix.mul_assoc, hn n, ← Matrix.mul_assoc, hi, Matrix.one_mul]
  have k2 : (m (AA D n)).1 = (Xi D + (m (BB D n)).1) * !![1, 1; 0, -1] := by
    have e1 : (m wS * m wT).1 = !![0, 1; 1, 0] * !![1, 1; 0, -1] := by
      rw [mST]; ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
    have e2 : (m (AA D n)).1 = (m (wd D.q ^ n)⁻¹).1 * (m (wd D.g₁)).1 * (m (tilW (wd D.p ^ n))).1 * (m wS * m wT).1 := by
      simp only [AA, map_mul, Matrix.SpecialLinearGroup.coe_mul]
    have e3 : (m (BB D n)).1 = (m (wd D.q ^ n)⁻¹).1 * (m (wd D.g₂)).1 * (m (wd D.p ^ n)).1 := by
      simp only [BB, map_mul, Matrix.SpecialLinearGroup.coe_mul]
    have e4 : Xi D + (m (BB D n)).1 = (m (wd D.q ^ n)⁻¹).1 * (m (wd D.g₁)).1 * !![0, 1; 1, 0] * (m (wd D.p ^ n)).1 := by
      rw [e3]; conv_lhs => rw [← k1]
      rw [Xi]; simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc]; abel
    rw [e2, e1, e4, ← Matrix.mul_assoc _ !![0, 1; 1, 0], Matrix.mul_assoc _ _ !![0, 1; 1, 0], m_til]
    simp only [Matrix.mul_assoc]
  rw [k2, Matrix.mul_apply, Fin.sum_univ_two, Matrix.add_apply, h0]; simp

/-- **Une famille infinie** à partir de la coïncidence `(s, a, b)` : deux suites de mots `A n`, `B n`,
dont les premières colonnes au rang 0 sont `(a, s)` et `(b, s)`, avec `J(A n) = u⁻¹ Σ(B n)` et le même dénominateur pour tout `n`,
et des dénominateurs strictement croissants. -/
def HasFamily (s a b : ℤ) : Prop := ∃ A B : ℕ → Word,
  ((m (A 0)).1 0 0 = a ∧ (m (A 0)).1 1 0 = s) ∧ ((m (B 0)).1 0 0 = b ∧ (m (B 0)).1 1 0 = s) ∧
  (∀ n, J (A n) = V * Sig (B n)) ∧ (∀ n, (m (A n)).1 1 0 = (m (B n)).1 1 0) ∧ StrictMono (fun n => (m (B n)).1 1 0)

theorem family_of_good (D : Dat) (h : good D = true) : HasFamily D.s D.a D.b := by
  simp only [good, Bool.and_eq_true] at h
  obtain ⟨hF, hI⟩ := h
  have hP := goodP_of_fast D hF
  simp only [goodI, Bool.and_eq_true, decide_eq_true_eq] at hI
  obtain ⟨⟨⟨⟨hc, hx⟩, hp⟩, hq⟩, hg⟩ := hI
  have eG := m_wd D.g₁
  have eH := m_wd D.g₂
  have eP := m_wd D.p
  have eQ := m_wd D.q
  refine ⟨AA D, BB D, ⟨?_, ?_⟩, ⟨?_, ?_⟩, coincidence D hP, fun n => ?_, ?_⟩
  · have e : (m (AA D 0)).1 = (m (wd D.g₁)).1 * (m wS * m wT).1 := by simp [AA]
    rw [e, eG, mST]; simp [toM, Matrix.mul_apply, Fin.sum_univ_two, hc.1]
  · have e : (m (AA D 0)).1 = (m (wd D.g₁)).1 * (m wS * m wT).1 := by simp [AA]
    rw [e, eG, mST]; simp [toM, Matrix.mul_apply, Fin.sum_univ_two, hc.2.1]
  · simp [BB, eH, toM, hc.2.2.1]
  · simp [BB, eH, toM, hc.2.2.2]
  · refine same_den D ?_ ?_ n
    · unfold Xi; rw [eG, eH]; simp [toM, Matrix.mul_apply, Fin.sum_univ_two, hc.2.1, hc.2.2.2]
    · unfold Xi; rw [eG, eH, eP, eQ]; ext i j
      have h0 : (irun D.g₁).2.2.2 = (irun D.g₂).2.2.1 := by rw [hc.2.1, hc.2.2.2]
      fin_cases i <;> fin_cases j <;> simp [toM, Matrix.mul_apply, Fin.sum_univ_two, h0] <;>
        first | linarith [hx.1] | linarith [hx.2.1] | linarith [hx.2.2.1] | linarith [hx.2.2.2]
  · have zP : ((m (wd D.p)).1 - 1) * ((m (wd D.p)).1 - 1) = 0 := by
      rw [eP]; ext i j
      fin_cases i <;> fin_cases j <;> simp [toM, Matrix.mul_apply, Fin.sum_univ_two] <;>
        first | linarith [hp.1] | linarith [hp.2.1] | linarith [hp.2.2.1] | linarith [hp.2.2.2]
    have zQ : ((m (wd D.q)).1 - 1) * ((m (wd D.q)).1 - 1) = 0 := by
      rw [eQ]; ext i j
      fin_cases i <;> fin_cases j <;> simp [toM, Matrix.mul_apply, Fin.sum_univ_two] <;>
        first | linarith [hq.1] | linarith [hq.2.1] | linarith [hq.2.2.1] | linarith [hq.2.2.2]
    set α := (irun D.g₂).2.2.1 * ((irun D.p).1 - 1) + (irun D.g₂).2.2.2 * (irun D.p).2.2.1 -
      ((irun D.q).2.2.1 * (irun D.g₂).1 + ((irun D.q).2.2.2 - 1) * (irun D.g₂).2.2.1) with hα
    set β := -((irun D.q).2.2.1 * ((irun D.g₂).1 * ((irun D.p).1 - 1) + (irun D.g₂).2.1 * (irun D.p).2.2.1) +
      ((irun D.q).2.2.2 - 1) * ((irun D.g₂).2.2.1 * ((irun D.p).1 - 1) + (irun D.g₂).2.2.2 * (irun D.p).2.2.1)) with hβ
    have key : ∀ n : ℕ, (m (BB D n)).1 1 0 = (irun D.g₂).2.2.1 + n * α + n ^ 2 * β := by
      intro n
      have e : (m (BB D n)).1 = (1 - (n : ℤ) • ((m (wd D.q)).1 - 1)) * (m (wd D.g₂)).1 * (1 + (n : ℤ) • ((m (wd D.p)).1 - 1)) := by
        rw [BB, map_mul, map_mul, map_inv, map_pow, map_pow, Matrix.SpecialLinearGroup.coe_mul,
          Matrix.SpecialLinearGroup.coe_mul, par_inv _ zQ, Matrix.SpecialLinearGroup.coe_pow, par_pow _ zP]
      rw [e, eP, eQ, eH, hα, hβ]
      generalize (n : ℤ) = N
      simp [-zsmul_eq_mul, toM, Matrix.mul_apply, Fin.sum_univ_two]; ring
    refine strictMono_nat_of_lt_succ (fun n => ?_)
    rw [key, key]; push_cast
    have hn : (0 : ℤ) ≤ n := Int.natCast_nonneg n
    nlinarith [hg.1, hg.2, mul_nonneg hn hg.2.le]

end Census
end Obstruction

#print axioms Obstruction.Census.family_of_good
