from r3 import *
def letters(w):
    out = []
    for g, n in w:
        if g == 'S':
            out += [(False, True)] * (n % 4)
        else:
            out += [(True, n > 0)] * abs(n)
    return out
def lean(L): return '[' + ', '.join('(%s, %s)' % (str(a).lower(), str(b).lower()) for a, b in L) + ']'
mats = {
 'G2': [[2515, 684], [2276, 619]], 'G2p': [[174271, -189968], [156996, -171137]],
 'M13': [[-1, -1], [2, 1]], 'N13a': [[12, -5], [-7, 3]], 'N13b': [[20, 3], [-7, -1]],
 'M13p': [[8, 1], [7, 1]], 'N13pa': [[-3, -1], [-14, -5]], 'N13pb': [[1, 0], [-14, 1]],
 'M16': [[1, -1], [1, 0]], 'N16a': [[15, 8], [-2, -1]], 'N16b': [[85, 43], [-2, -1]],
 'M16p': [[-101, 10], [-91, 9]], 'N16pa': [[4, -1], [-7, 2]], 'N16pb': [[24, 7], [-7, -2]],
}
for f in [(17, 15), (947, 857)]:
    mats['f%d' % f[0]] = mat_with_col(*f)
    fp = partner(f); mats['f%dp' % f[0]] = mat_with_col(*fp); print(f, fp, mats['f%d' % f[0]], mats['f%dp' % f[0]])
import json
out = {}
for k, M in mats.items():
    w = word_of(M); L = letters(w); out[k] = (M, L)
    print(k, M, len(L))
json.dump({k: (M, [[a, b] for a, b in L]) for k, (M, L) in out.items()}, open('words.json', 'w'))
