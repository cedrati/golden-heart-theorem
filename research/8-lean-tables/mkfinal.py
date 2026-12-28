import sys
def fin(a,b,na,nb,nf):
    P=lambda n,k:" ++ ".join("%s.part%d"%(n,i+1) for i in range(k))
    G=lambda n,k:", ".join("%s.part%d_good"%(n,i+1) for i in range(k))
    o="".join("import %s%d\n"%(n,i+1) for n in (a,b) if n for i in range(nf))
    o='''/-
Résultat final : deux tables de coïncidences, et la preuve que chacune est le premier terme d'une famille infinie.
Lean refait tous les calculs. Ce que Lean ne dit pas : que les tables sont complètes (cela vient des recherches calculées).
-/
'''+o+'''namespace Obstruction
namespace Census

theorem families {t : List Dat} (h : t.all good = true) : ∀ D ∈ t, HasFamily D.s D.a D.b :=
  fun D hD => family_of_good D (List.all_eq_true.mp h D hD)
/-- Les triplets `(s, a, b)` d'une table, rangés dans l'ordre strict (donc sans répétition). -/
def lt3 (x y : Dat) : Bool := decide (x.s < y.s ∨ (x.s = y.s ∧ (x.a < y.a ∨ (x.a = y.a ∧ x.b < y.b))))
def sorted : List Dat → Bool
  | x :: y :: l => lt3 x y && sorted (y :: l)
  | _ => true
'''
    for n,N,nm,cond,ds in ((a,na,'table3000','0 < D.s ∧ D.s < 3000','Table 1 : %d coïncidences de dénominateur `s < 3000`.'),(b,nb,'table30000','0 < D.s ∧ D.s < 30000 ∧ 3 ≤ D.a - D.b ∧ D.a - D.b ≤ 9','Table 2 : %d coïncidences avec `s < 30000` et `a − b` entre 3 et 9.')):
        if not n: continue
        o+="\n/-- "+ds%N+" -/\ndef %s : List Dat := %s\n"%(nm,P(n,nf))
        o+="theorem %s_length : %s.length = %d := by decide +kernel\n"%(nm,nm,N)
        o+="theorem %s_sorted : sorted %s = true := by decide +kernel\n"%(nm,nm)
        o+="theorem %s_bounds : ∀ D ∈ %s, %s := by decide +kernel\n"%(nm,nm,cond)
        o+="theorem %s_good : %s.all good = true := by\n  simp only [%s, List.all_append, Bool.and_true, %s]\n"%(nm,nm,nm,G(n,nf))
        o+="/-- **Chaque coïncidence de la table est le premier terme d'une famille infinie de coïncidences exactes.** -/\ntheorem %s_families : ∀ D ∈ %s, HasFamily D.s D.a D.b := families %s_good\n"%(nm,nm,nm)
    o+="\nend Census\nend Obstruction\n\n"+"".join("#print axioms Obstruction.Census.%s_%s\n"%(nm,x) for n,nm in ((a,'table3000'),(b,'table30000')) if n for x in ('families','length','sorted','bounds'))
    return o
if __name__=='__main__':
    if len(sys.argv)>1: open('TestF.lean','w').write(fin('Test_',None,40,0,2))
    else: open('EveryFamily.lean','w').write(fin('Below3000_','Below30000_',767,741,4))
