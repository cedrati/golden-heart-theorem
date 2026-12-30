import json
from r3 import *
W = json.load(open('words.json'))
def rep_letters(L):
    M = I2
    for b, s in L:
        if b: M = mm(M, T if s else Ti)
        else: M = mm(M, S if s else Si)
    return M
def lit(p): return '⟨%d, %d, %d⟩' % tuple(p)
def lit4(M): return '(%s, %s, %s, %s)' % (lit(M[0][0]), lit(M[0][1]), lit(M[1][0]), lit(M[1][1]))
def zl(M): return '(%d, %d, %d, %d)' % (M[0][0], M[0][1], M[1][0], M[1][1])
def lean(L): return '[' + ', '.join('(%s, %s)' % (str(bool(a)).lower(), str(bool(b)).lower()) for a, b in L) + ']'
out = []
for k, (M, L) in W.items():
    out.append('def L_%s : List (Bool × Bool) := %s' % (k, lean(L)))
    out.append('theorem ev3_%s : ev3 L_%s = %s := by decide +kernel' % (k, k, lit4(rep_letters(L))))
    out.append('theorem evZ_%s : L7.evZ L_%s = %s := by decide +kernel' % (k, k, zl(M)))
    out.append('')
print('\n'.join(out))
print('-- h:', lit4(rep_letters(L0)))
