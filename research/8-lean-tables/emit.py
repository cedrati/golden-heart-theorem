import pickle
L=lambda w:"["+", ".join(map(str,w))+"]"
def emit(name,rows,bound,title,nf,k0):
    n=len(rows); size=-(-n//nf); mods=[]
    for f in range(nf):
        c=rows[f*size:(f+1)*size]; mod="%s%d"%(name,f+1); mods.append((mod,f*size,len(c)))
        o="/- %s Partie %d/%d. Fichier engendré par `census_emit.py`. Une donnée par théorème, vérifiée par le noyau de Lean. -/\nimport Census\nnamespace Obstruction\nnamespace Census\nnamespace %s\n\n"%(title,f+1,nf,name)
        for i,r in enumerate(c,f*size):
            o+="def d%d : Dat := ⟨%d, %d, %d, %s, %s, %s, %s⟩\ntheorem g%d : good d%d = true := by decide +kernel\n"%(i,r[1],r[2]%r[1] if 0 else r[2],r[3],L(r[5]),L(r[6]),L(r[7]),L(r[8]),i,i)
        ids=list(range(f*size,f*size+len(c))); cs=[ids[j:j+16] for j in range(0,len(ids),16)]
        for j,x in enumerate(cs):
            o+="\ndef c%d_%d : List Dat := ["%(f+1,j)+", ".join("d%d"%i for i in x)+"]\n"
            o+="theorem c%d_%d_good : c%d_%d.all good = true := by\n  simp only [c%d_%d, List.all_cons, List.all_nil, Bool.and_true, "%((f+1,j)*3)+", ".join("g%d"%i for i in x)+"]\n"
        o+="\ndef part%d : List Dat := "%(f+1)+" ++ ".join("c%d_%d"%(f+1,j) for j in range(len(cs)))+"\n"
        o+="theorem part%d_good : part%d.all good = true := by\n  simp only [part%d, List.all_append, Bool.and_true, "%(f+1,f+1,f+1)+", ".join("c%d_%d_good"%(f+1,j) for j in range(len(cs)))+"]\n"
        o+="\nend %s\nend Census\nend Obstruction\n"%name
        open(mod+".lean",'w').write(o)
    print(name,[m for m in mods])
import sys
if __name__=='__main__':
    d=sorted(pickle.load(open('data.pkl','rb')),key=lambda r:r[1:4])
    e=sorted(pickle.load(open('data2.pkl','rb')),key=lambda r:r[1:4])
    if len(sys.argv)>1: emit('Test_',d[:40],0,'test',2,0); sys.exit()
    emit('Below3000_',d,3000,"Les 767 coïncidences de dénominateur `s < 3000` (une par polynôme, d'après le recensement calculé).",4,0)
    emit('Below30000_',e,30000,"Les 741 coïncidences avec `s < 30000` et `a − b` entre 3 et 9 (aux symétries près, d'après la recherche calculée).",4,0)
