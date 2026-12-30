"""GAP5 : l'ensemble des niveaux |k| (orbite t=+-2 des jumelles, S2 n <= 1e11, |k| <= 285) est-il contenu dans
l'ensemble des entiers representes (eventuellement non primitivement) par AU MOINS UNE forme binaire de discriminant Delta ?
Critere local exact : k represente par une forme de disc Delta <=> il existe g, g^2 | k, et b avec b^2 = Delta mod 4k/g^2.
On cherche les Delta (|Delta| <= 200000, Delta = 0,1 mod 4, non carre) qui representent TOUS les niveaux observes ;
pour ceux-la on dit si 2..8 sont exclus.  Meme test pour le controle temoin t=+-1 (niveaux k != 0)."""
import json
from collections import Counter
def levels_twins():
    S = set()
    for l in open('../S2/small_1-9-11-2-2_100000000000.txt'):
        n, Y, d = map(int, l.split())
        if n % 7 in (2, 5): S.add(abs(d)//1680)
    return sorted(S)
def levels_json(c, t0):
    J = json.load(open('gap2_%s_1000000000.json' % c)); S = set()
    for z, Y, n, d in J['pts']:
        t = (z*Y) % 7
        if min(t, 7 - t) == t0 and abs(d) <= 285*1680: S.add(abs(d)//1680)
    return sorted(S)
def sqmod(D, M):
    M = abs(M); return any((b*b - D) % M == 0 for b in range(M))
def rep(D, k):
    if k == 0: return False
    g = 1
    while g*g <= k:
        if k % (g*g) == 0 and sqmod(D, 4*(k//(g*g))): return True
        g += 1
    return False
cache = {}
def test(L, name):
    L = [k for k in L if k > 0]
    good = []
    for D in list(range(-200000, 200001)):
        if D % 4 not in (0, 1) or D == 0: continue
        if D > 0 and int(D**0.5)**2 == D: continue
        if all(rep(D, k) for k in L): good.append(D)
    print('%s : %d niveaux > 0 (<= 285) ; Delta qui les representent tous : %d' % (name, len(L), len(good)))
    for D in good[:30]:
        print('   Delta=%d : 2..8 representes ? %s' % (D, [k for k in range(2, 9) if rep(D, k)]))
    return good
if __name__ == '__main__':
    import sys
    Lt = levels_twins(); print('niveaux jumelles :', Lt)
    # test rapide : on ne garde que les Delta qui representent les 12 premiers niveaux, puis tous
    g = test(Lt, 'jumelles t=+-2')
    Lw = levels_json('witness', 1); print('niveaux temoin t=+-1 (n<=1e9) :', Lw[:40])
    test(Lw, 'temoin t=+-1')
