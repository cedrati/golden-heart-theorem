from r3 import *
def inv(M): return [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]]
def decomp(B):
    a = gcd(B[0][0], B[1][0])
    M0 = mat_with_col(B[0][0]//a, B[1][0]//a)
    H = zm(inv(M0), B)
    assert H[1][0] == 0 and H[0][0] == a
    dl = H[1][1]; beta = H[0][1]
    assert a % dl == 0, (a, dl)
    N = mat_with_col(beta, dl)
    return M0, a//dl, N
fams = {('13', 4): ((-2, 3), (4, 1)), ('13', 8): ((-2, 3), (4, 1)), ('16', 2): ((7, 3), (7, 1)), ('16', 12): ((7, 3), (7, 1))}
for (nm, t0), (r0, r1) in fams.items():
    # f(t) = (r0[0] t + r0[1], r1[0] t + r1[1]), t = t0 + 14 k
    B = [[14*r0[0], r0[0]*t0 + r0[1]], [14*r1[0], r1[0]*t0 + r1[1]]]
    M0, s, N = decomp(B)
    f1 = lambda k: (B[0][0]*k + B[0][1], B[1][0]*k + B[1][1])
    # partner: P B
    Bp = [[((E[0][0]-1)*B[0][j] + E[0][1]*B[1][j]), (E[1][0]*B[0][j] + (E[1][1]-1)*B[1][j])] for j in range(2)]
    Bp = [[Bp[0][0], Bp[1][0]], [Bp[0][1], Bp[1][1]]]
    assert all(x % 28 == 0 for r in Bp for x in r), Bp
    Bp = [[x//28 for x in r] for r in Bp]
    M0p, sp, Np = decomp(Bp)
    print(nm, t0, 'B', B, 'M0', M0, 's', s, 'N', N, '| Bp', Bp, 'M0p', M0p, 'sp', sp, 'Np', Np)
    for k in [-2, -1, 0, 1, 2]:
        t = t0 + 14*k
        w = word_of(M0) + [('T', s*k)] + word_of(N); w2 = word_of(M0p) + [('T', sp*k)] + word_of(Np)
        assert tuple(x[0] for x in col(rep(w))) == f1(k)
        r = D(w, w2)
        c = [-13440 if t0 == 4 else 20160, 5780, -750, 10] if nm == '13' else [6720, 4140, -6510, 1590]
        print('  k', k, r, sum(ci*t**i for i, ci in enumerate(c)))
