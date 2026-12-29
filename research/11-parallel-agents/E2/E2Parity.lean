/-
E2 : noyau fini du théorème de parité (vérifié par le noyau Lean, `decide`).
R = F₂[x]/x³ codé par Nat 0..7 (bit i = coefficient de x^i), u = 1+x (=3), u⁻¹ = 1+x+x² (=7).
`phiTab` : table de φ : SL₂(ℤ/4) → GL₂(R) (48 entrées, matrice (a,b,c,d) ↦ [p,q,r,s]).
Théorèmes :
* `phi_T`, `phi_S` : φ(T mod 4) = (u,1;0,u⁻¹), φ(S mod 4) = (0,1;1,0) ;
* `phi_hom` : φ est multiplicatif sur SL₂(ℤ/4) (48 × 48 produits) ;
* `core_inv` : pour toute donnée (E,m,f,f′) mod 4 avec det E ≡ −1, tr E ≡ −m², E mod 2 involution,
  (E−I)f ≡ m f′, (E−I)f′ ≡ −m f − (m²+2) f′, f et f′ primitifs mod 2 :
  det(M v_f, v_f′) ≡ x² dans R, où M = φ(EW)K̄₀ − I, K̄₀ = (x²,1;1,x²) ;
* `core_odd` : même énoncé avec E ≡ I ou E d'ordre 3 mod 2 : det ≡ 0 dans R.
-/
namespace E2

def rmul (a b : Nat) : Nat :=
  (((if a % 2 = 1 then b else 0) ^^^ (if (a / 2) % 2 = 1 then b * 2 else 0)) ^^^
    (if (a / 4) % 2 = 1 then b * 4 else 0)) % 8

abbrev M4 := List Nat

def phiTab : List (List Nat × List Nat) := [
  ([0,1,3,0],[0,1,1,0]),
  ([0,1,3,1],[0,3,7,1]),
  ([0,1,3,2],[0,5,5,4]),
  ([0,1,3,3],[0,7,3,1]),
  ([0,3,1,0],[0,1,1,0]),
  ([0,3,1,1],[0,7,3,1]),
  ([0,3,1,2],[0,5,5,4]),
  ([0,3,1,3],[0,3,7,1]),
  ([1,0,0,1],[1,0,0,1]),
  ([1,0,1,1],[3,0,1,7]),
  ([1,0,2,1],[5,0,4,5]),
  ([1,0,3,1],[7,0,1,3]),
  ([1,1,0,1],[3,1,0,7]),
  ([1,1,1,2],[5,3,3,4]),
  ([1,1,2,3],[7,5,4,7]),
  ([1,1,3,0],[1,7,3,0]),
  ([1,2,0,1],[5,4,0,5]),
  ([1,2,1,3],[7,4,5,7]),
  ([1,2,2,1],[1,4,4,1]),
  ([1,2,3,3],[3,4,5,3]),
  ([1,3,0,1],[7,1,0,3]),
  ([1,3,1,0],[1,3,7,0]),
  ([1,3,2,3],[3,5,4,3]),
  ([1,3,3,2],[5,7,7,4]),
  ([2,1,1,1],[4,7,7,5]),
  ([2,1,1,3],[4,3,3,5]),
  ([2,1,3,0],[4,5,5,0]),
  ([2,1,3,2],[4,1,1,4]),
  ([2,3,1,0],[4,5,5,0]),
  ([2,3,1,2],[4,1,1,4]),
  ([2,3,3,1],[4,3,3,5]),
  ([2,3,3,3],[4,7,7,5]),
  ([3,0,0,3],[1,0,0,1]),
  ([3,0,1,3],[7,0,1,3]),
  ([3,0,2,3],[5,0,4,5]),
  ([3,0,3,3],[3,0,1,7]),
  ([3,1,0,3],[7,1,0,3]),
  ([3,1,1,2],[5,7,7,4]),
  ([3,1,2,1],[3,5,4,3]),
  ([3,1,3,0],[1,3,7,0]),
  ([3,2,0,3],[5,4,0,5]),
  ([3,2,1,1],[3,4,5,3]),
  ([3,2,2,3],[1,4,4,1]),
  ([3,2,3,1],[7,4,5,7]),
  ([3,3,0,3],[3,1,0,7]),
  ([3,3,1,0],[1,7,3,0]),
  ([3,3,2,1],[7,5,4,7]),
  ([3,3,3,2],[5,3,3,4])]

def phi (g : List Nat) : List Nat := ((phiTab.find? (fun p => p.1 == g)).map Prod.snd).getD [0,0,0,0]

def mmR (A B : List Nat) : List Nat :=
  [rmul (A.getD 0 0) (B.getD 0 0) ^^^ rmul (A.getD 1 0) (B.getD 2 0),
   rmul (A.getD 0 0) (B.getD 1 0) ^^^ rmul (A.getD 1 0) (B.getD 3 0),
   rmul (A.getD 2 0) (B.getD 0 0) ^^^ rmul (A.getD 3 0) (B.getD 2 0),
   rmul (A.getD 2 0) (B.getD 1 0) ^^^ rmul (A.getD 3 0) (B.getD 3 0)]

def mm4 (A B : List Nat) : List Nat :=
  [(A.getD 0 0 * B.getD 0 0 + A.getD 1 0 * B.getD 2 0) % 4,
   (A.getD 0 0 * B.getD 1 0 + A.getD 1 0 * B.getD 3 0) % 4,
   (A.getD 2 0 * B.getD 0 0 + A.getD 3 0 * B.getD 2 0) % 4,
   (A.getD 2 0 * B.getD 1 0 + A.getD 3 0 * B.getD 3 0) % 4]

theorem phi_T : phi [1,1,0,1] = [3,1,0,7] := by decide
theorem phi_S : phi [0,3,1,0] = [0,1,1,0] := by decide

theorem phi_hom : phiTab.all (fun p => phiTab.all (fun q => phi (mm4 p.1 q.1) == mmR p.2 q.2)) = true := by decide +kernel

def r4 : List Nat := [0,1,2,3]

/-- some lift in SL₂(ℤ/4) of a column (f0,f1) primitive mod 2 -/
def lift (f0 f1 : Nat) : List Nat :=
  ((r4.flatMap (fun b => r4.map (fun d => [f0, b, f1, d]))).find?
    (fun g => (f0 * g.getD 3 0 + 3 * g.getD 1 0 * f1) % 4 == 1)).getD [1,0,0,1]

def Dbar (e0 e1 e2 e3 f0 f1 g0 g1 : Nat) : Nat :=
  let M0 := mmR (phi [e1, e0, e3, e2]) [4,1,1,4]
  let M := [M0.getD 0 0 ^^^ 1, M0.getD 1 0, M0.getD 2 0, M0.getD 3 0 ^^^ 1]
  let gf := phi (lift f0 f1)
  let gp := phi (lift g0 g1)
  let v0 := gf.getD 0 0; let v1 := gf.getD 2 0; let w0 := gp.getD 0 0; let w1 := gp.getD 2 0
  let a := rmul (M.getD 0 0) v0 ^^^ rmul (M.getD 1 0) v1
  let b := rmul (M.getD 2 0) v0 ^^^ rmul (M.getD 3 0) v1
  rmul a w1 ^^^ rmul b w0

/-- type of E mod 2 : 0 identity, 1 involution, 2 order 3 -/
def typ (e0 e1 e2 e3 : Nat) : Nat :=
  if e0 % 2 = 1 ∧ e1 % 2 = 0 ∧ e2 % 2 = 0 ∧ e3 % 2 = 1 then 0
  else if (e0 + e3) % 2 = 0 then 1 else 2

def admissible (e0 e1 e2 e3 m f0 f1 g0 g1 : Nat) : Bool :=
  ((e0 * e3 + 4 * 4 - e1 * e2) % 4 == 3) && ((e0 + e3 + m * m) % 4 == 0) &&
  (f0 % 2 == 1 || f1 % 2 == 1) && (g0 % 2 == 1 || g1 % 2 == 1) &&
  ((e0 + 3) * f0 + e1 * f1 + 3 * m * g0) % 4 == 0 && (e2 * f0 + (e3 + 3) * f1 + 3 * m * g1) % 4 == 0 &&
  ((e0 + 3) * g0 + e1 * g1 + m * f0 + (m * m + 2) * g0) % 4 == 0 &&
  (e2 * g0 + (e3 + 3) * g1 + m * f1 + (m * m + 2) * g1) % 4 == 0

def check (target : Nat → Nat) : Bool :=
  r4.all fun e0 => r4.all fun e1 => r4.all fun e2 => r4.all fun e3 => r4.all fun m =>
  r4.all fun f0 => r4.all fun f1 => r4.all fun g0 => r4.all fun g1 =>
    !(admissible e0 e1 e2 e3 m f0 f1 g0 g1) || Dbar e0 e1 e2 e3 f0 f1 g0 g1 == target (typ e0 e1 e2 e3)

set_option maxHeartbeats 0 in
theorem core : check (fun t => if t = 1 then 4 else 0) = true := by decide +kernel

#print axioms core
#print axioms phi_hom
#print axioms phi_T

end E2
