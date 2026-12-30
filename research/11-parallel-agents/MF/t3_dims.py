"""T3 : dimensions de S_4(Gamma_0(N)), N | 196, et newforms (PARI)."""
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
for N in (1, 2, 4, 7, 14, 28, 49, 98, 196):
    dS = pari('mfdim([%d,4],1)' % N); dN = pari('mfdim([%d,4],0)' % N)
    dE = pari('mfdim([%d,4],3)' % N); dM = pari('mfdim([%d,4],4)' % N)
    print('N=%3d : dim M4=%s, S4=%s, S4new=%s, E4=%s (=nb de pointes)' % (N, dM, dS, dN, dE))
    if int(dN) > 0:
        mf = pari('mfinit([%d,4],0)' % N)
        sp = pari.mfsplit(mf, 0, 1)
        for i, v in enumerate(sp[0]):
            F = pari.mfeigenbasis(mf)[i]
            co = pari.mfcoefs(F, 7)
            pol = pari.mffields(mf)[i]
            print('     newform %d : corps %s, a_1..a_7 = %s' % (i, pol, co[1:]))
