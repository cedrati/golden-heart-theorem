from gen import *
def mat(M): return "!![%s,\n      %s;\n      %s,\n      %s]"%tuple(lp(x) for x in M)
def chain(name,w,out,used):
    """lemmas name_k : rep u (first k letters) = explicit matrix; returns explicit matrix"""
    pre=[];P=None
    for i,(l,k) in enumerate(w):
        L="wS" if l=='S' else "wT ^ (%d : ℤ)"%k
        if l=='T': used.add(k)
        val="rS1 u" if l=='S' else "rT_%s u hd"%(str(k).replace('-','m'))
        pre.append((l,k)); M=rho(pre)
        word_="(" + " * ".join("wS" if a=='S' else "wT ^ (%d : ℤ)"%b for a,b in pre)+")" if len(pre)>1 else "("+L+")"
        if i==0: pf="  exact %s"%val
        else: pf="  rw [rep_mul, %s_%d u hd, %s]\n  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> (try field_simp) <;> (try ring)"%(name,i,val)
        out.append("theorem %s_%d : (rep u %s).1 =\n    %s := by\n  have hu : (u : K) ≠ 0 := u.ne_zero\n%s\n"%(name,i+1,word_,mat(M),pf))
    return rho(w),len(w)
def build(hearts,ns,title):
    used=set(); body=[]; fin=[]
    for h in hearts:
        D=data(*h); n=D['nm']; X=D['X']; ch=[]
        for k in ('w1','w2','wp','wq'): D[k+'n']=chain("%s_%s"%(n,k),D[k],ch,used)[1]
        body+=ch
        for k,nm in (('w1','g₁'),('w2','g₂'),('wp','P'),('wq',"P'")): fin.append("/-- Cœur `%s` : le mot `%s`. -/\ndef %s%s : Word := %s\n"%(n,nm,n,{'w1':'G1','w2':'G2','wp':'P','wq':'Q'}[k],lean(D[k])))
        fin.append("/-- La matrice `Λ` du cœur : translation de %d/%d en `u = 1`. -/\ndef %sX (u : Kˣ) : Matrix (Fin 2) (Fin 2) K :=\n    %s\n"%(D['t'],D['m'],n,mat(X)))
        pre="  have hu : (u : K) ≠ 0 := u.ne_zero\n"; E="ext i j; fin_cases i <;> fin_cases j <;> simp [%s] <;> field_simp <;> ring"
        fin.append("theorem %s_seed : (rep u %sG1).1 * K0 (u : K) - (rep u %sG2).1 = %sX u := by\n%s  unfold %sG1 %sG2; rw [%s_w1_%d u hd, %s_w2_%d u hd]\n  %s\n"%(n,n,n,n,pre,n,n,n,D['w1n'],n,D['w2n'],E%("%sX, K0, Matrix.mul_apply, Fin.sum_univ_two"%n)))
        fin.append("theorem %s_T : %sX u * rT (u : K) = rT (u : K) * %sX u := by\n%s  %s\n"%(n,n,n,pre,E%("%sX, rT, Matrix.mul_apply, Fin.sum_univ_two"%n)))
        fin.append("/-- `Λ` transporte la parabolique en %s sur la parabolique en %s. -/\ntheorem %s_P : %sX u * (rep u %sP).1 = (rep u %sQ).1 * %sX u := by\n%s  unfold %sP %sQ; rw [%s_wp_%d u hd, %s_wq_%d u hd]\n  %s\n"%(D['c'],D['f'],n,n,n,n,n,pre,n,n,n,D['wpn'],n,D['wqn'],E%("%sX, Matrix.mul_apply, Fin.sum_univ_two"%n)))
        D['X']=X; h_=D
    tl=[]
    for k in sorted(used):
        M=rho([('T',k)])
        tl.append("theorem rT_%s : (rep u (wT ^ (%d : ℤ))).1 =\n    %s := by\n  have hu : (u : K) ≠ 0 := u.ne_zero\n  have hd2 : (u : K) ^ 2 - 1 ≠ 0 := by\n    intro h; apply hd; field_simp; linear_combination h\n  have hd3 : -1 + (u : K) ^ 2 ≠ 0 := by intro h; apply hd2; linear_combination h\n  rw [rep_Tz u hd]\n  ext i j; fin_cases i <;> fin_cases j <;> simp <;> (try field_simp) <;> first | exact hd3 | ring1 | (ring_nf; exact hd3)\n"%(str(k).replace('-','m'),k,mat(M)))
    last=[]
    for h in hearts:
        D=data(*h); n=D['nm']; A=gam(D['a'],D['s']); B=gam(D['b'],D['s'])
        tpl="""/-- **Cœur N** (écart M_, pas T_/M_). Paire de départ : le nœud S_/(−A_) et la fraction B_/S_.
Toute paire `(g, g')` engendrée à partir de `(1, 1)` par `T` et par `(P, P')` donne une coïncidence exacte. -/
theorem N_laurent {g g' : Word} (hA : AdmG [(NP, NQ)] 1 1 g g') :
    J (g'⁻¹ * NG1 * tilW g * (wS * wT)) = V * Sig (g'⁻¹ * NG2 * g) := by
  refine seed_laurent NG1 NG2 (NX uK) (NX uK 0 0) [(NP, NQ)] 1 1 (N_seed uK dK) (N_T uK) ?_ ?_ hA
  · intro q hq; simp only [List.mem_singleton] at hq; subst hq; exact N_P uK dK
  · ext i; fin_cases i <;> simp [NX, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- La paire de départ : premières colonnes `(A_, S_)` et `(B_, S_)`. -/
theorem N_start : (m (NG1 * (wS * wT))).1 0 0 = A_ ∧ (m (NG1 * (wS * wT))).1 1 0 = S_ ∧
    (m NG2).1 0 0 = B_ ∧ (m NG2).1 1 0 = S_ := by
  unfold NG1 NG2
  simp only [map_mul, map_zpow, m_S, m_T]; refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel
"""
        import re
        tpl=re.sub(r"\bN(?=_|G1|G2|P\b|Q\b|X\b|\*)",n,tpl)
        for k,v in (("M_",D['m']),("T_/",str(D['t'])+"/"),("S_",D['s']),("A_",D['a']),("B_",D['b'])): tpl=re.sub(r"(?<![A-Za-z0-9_])"+re.escape(k),str(v),tpl)
        last.append(tpl)
    s="""/-
%s
Fichier engendré par `gen.py` et `mk.py` (research/8-lean-tables), puis vérifié par Lean : chaque produit de matrices est calculé
par petites étapes. Méthode : le théorème général de la graine, `seed_laurent` (Seed.lean).
-/
import Seed
namespace Obstruction
namespace %s
open Matrix Golden F3 Heart

section Field
variable {K : Type*} [Field K] (u : Kˣ)

theorem rS1 : (rep u wS).1 = !![0, -1; 1, 0] := by rw [rep_S]; exact repS_val

variable (hd : (u : K) - (u : K)⁻¹ ≠ 0)
include hd

"""%(title,ns)
    s+="\n".join(tl)+"\n"+"\n".join(body)
    # definitions and final matrix lemmas: defs must not include hd
    s=s+"\nomit hd\n" 
    out=s+"\nend Field\n\nsection Hearts\nvariable {K : Type*} [Field K]\n\n"+"\n".join(x for x in fin if x.startswith("/-- Cœur") or x.startswith("/-- La matrice"))
    out=out.replace("def ","noncomputable def ") if False else out
    out+="\nvariable (u : Kˣ)\n\n"+"\n".join(x.replace("(u : Kˣ) ","") if False else x for x in fin if x.startswith("theorem") and "_T :" in x)
    out+="\nvariable (hd : (u : K) - (u : K)⁻¹ ≠ 0)\ninclude hd\n\n"+"\n".join(x for x in fin if "_seed :" in x or "_P :" in x)
    out+="\nend Hearts\n\nlocal notation \"LP\" => LaurentPolynomial ℤ\nlocal notation \"V\" => (((uL⁻¹ : LPˣ) : LP))\n\n"+"\n".join(last)
    out+="\nend %s\nend Obstruction\n\n"%ns+"\n".join("#print axioms Obstruction.%s.%s_laurent\n#print axioms Obstruction.%s.%s_start"%(ns,h[0],ns,h[0]) for h in hearts)+"\n"
    return out
import sys
sel=sys.argv[1].split(','); open(sys.argv[2],'w').write(build([h for h in H if h[0] in sel],sys.argv[3],"Six cœurs de plus (pas 2/3, 1/2, 6/7, 3/4, 8/9 avec deux départs, 5/9) : "+", ".join(sel)))
