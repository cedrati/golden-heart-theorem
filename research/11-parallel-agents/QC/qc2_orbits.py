"""QC2 : invariants de classe.  Q_cl n'est defini qu'a l'action affine Q -> Q|g + r_g pres (g dans Gamma_0^0(14), QC1).
(a) r_g = 0 mod 140 (QC1) => Q mod 140 se transforme lineairement ; (b) orbites affines de Q mod M sous Gamma_0^0(14)
(generateurs : T14, L14, -I et 24 elements aleatoires ; controle avec un 2e jeu independant), avec ou sans
la symetrie eps : x -> -x  (Q' = -Q|diag(-1,1), qui envoie d2 sur -d2 et zeros sur zeros, car H est impaire).
Pour chaque M, on dit quelles classes ont la meme orbite."""
import random, sys
from qclib import *
def gens(seed):
    rng = random.Random(seed)
    gs = [(1, 14, 0, 1), (1, 0, 14, 1), (-1, 0, 0, -1)] + [rand_gamma(rng) for _ in range(24)]
    return [(g, r_H(g)) for g in gs]
G1, G2 = gens(11), gens(12)
EPS = (-1, 0, 0, 1)
def step(Q, g, r, M): 
    q = aff(Q, g, r); return tuple(int(x) % M for x in q)
def epsQ(Q, M):
    q = act(Q, EPS); return tuple((-int(x)) % M for x in q)
def orbit(Q0, M, G, witheps):
    Q0 = tuple(int(x) % M for x in Q0); seen = {Q0}; todo = [Q0]
    while todo:
        Q = todo.pop()
        nxt = [step(Q, g, r, M) for g, r in G]
        if witheps: nxt.append(epsQ(Q, M))
        for q in nxt:
            if q not in seen: seen.add(q); todo.append(q)
    return frozenset(seen)
def main():
    Ms = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49]
    for M in Ms:
        for witheps in (False, True):
            orbs = {}
            for key in DATA:
                o1 = orbit(DATA[key][2], M, G1, witheps)
                o2 = orbit(DATA[key][2], M, G2, witheps)
                assert o1 == o2, (M, key)
                orbs[key] = o1
            groups = []
            for key in DATA:
                for gr in groups:
                    if orbs[gr[0]] == orbs[key]: gr.append(key); break
                else: groups.append([key])
            tag = ' '.join('{%s}' % ','.join(g) for g in groups)
            sep = any(set(g) & set(STER) and set(g) & set(FERT) for g in groups)
            print('M=%2d %s : tailles %s ; classes de meme orbite : %s ; jumelle et fertile dans la meme orbite : %s'
                  % (M, 'avec eps' if witheps else 'sans eps', [len(orbs[k]) for k in DATA], tag, 'oui' if sep else 'NON'))
        sys.stdout.flush()

if __name__ == "__main__": main()
