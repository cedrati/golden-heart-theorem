"""Task 1: rho vs reduced Burau; K0 vs Delta / mirror. Exact sympy."""
from b3lib import *
out = []
P = lambda *a: out.append(' '.join(str(x) for x in a))
z = lambda M: sp.simplify(M) == sp.zeros(2)
# braid relation for psi and for rho
P('psi braid relation:', z(ps1*ps2*ps1 - ps2*ps1*ps2))
P('rho braid relation (sigma1=T, sigma2=STS^-1):', z(rs1*rs2*rs1 - rs2*rs1*rs2))
P('rho(sigma2) =', S(rs2).tolist())
# the identification
D = sp.diag(1, 1/u)
for name, r, p in [('s1', rs1, ps1), ('s2', rs2, ps2)]:
    lhs = r; rhs = (1/u) * D * p.subs(t, -u**2) * D.inv()
    P(f'rho({name}) == u^-1 D psi({name})|t=-u^2 D^-1 :', z(lhs - rhs))
# eigenvalue ratio argument: psi(s1) has eigenvalues {-t,1}; rho(T) has {u,1/u}
P('eigenvalues psi(s1):', list(ps1.eigenvals()), ' rho(T):', list(rT.eigenvals()))
# can t = +q work, with any scalar c and any invertible conjugator?  ratio of eigenvalues must match
P('t = +u^2 would need ratio -t = u^{+-2}, i.e. -u^2 = u^{+-2}: impossible identically -> NO (only t = -u^{+-2})')
# Delta, Delta^2
Dl = [1, 2, 1]
P('pi(Delta) =', piZ(Dl).tolist(), '= S^-1 :', piZ(Dl) == Sz.inv())
P('rho(Delta) == rho(S)^-1 :', z(rhoB(Dl) - rS.inv()))
P('psi(Delta^2) =', S(burau(Dl*2)).tolist())
P('rho(Delta^2) =', S(rhoB(Dl*2)).tolist())
# K0: twisted relation, square, link with Delta and mirror J
J = sp.diag(1, -1)
P('W T W = L :', W*Tz*W == L, '; W S W = S^-1 :', W*Sz*W == Sz.inv())
P('rho(L)K0 == K0 rho(T):', z(S(rS*rT.inv()*rS.inv())*K0 - K0*rT), '; rho(S^-1)K0 == K0 rho(S):', z(rS.inv()*K0 - K0*rS))
P('K0^2 =', S(K0*K0).tolist(), ' (= N6 I, N6 =', sp.factor(N6), ')')
P('W = -J*S :', W == -J*Sz, ' (so g~ = WgW = J (S g S^-1) J = mirror(conj by pi(Delta)^-1 of g))')
P('J-conjugation on generators: J T J = T^-1 :', J*Tz*J == Tz.inv(), '; J s2 J = s2^-1 :', J*s2z*J == s2z.inv())
KJ = S(rS.inv()*K0)
P('K_J = rho(S)^-1 K0 =', KJ.tolist())
P('rho(T^-1) K_J == K_J rho(T):', z(rT.inv()*KJ - KJ*rT), '; rho(s2^-1) K_J == K_J rho(s2):', z(rs2.inv()*KJ - KJ*rs2))
# is K0 (or K0/sqrt N6) in the image of rho up to scalar?  rho(B3) has det u^{-...}: det rho = 1, det K0 = -N6
P('det K0 =', sp.factor(K0.det()), ' ; det(rho)=1, so K0/sqrt(N6) has det -1: not in scalar*rho(B3) (whose dets are squares*1)')
# trace test: if K0 = c rho(g) then tr(K0) = 0 forces tr rho(g)=0: g of order 4 (S-conjugate); test K0 vs c*rho(S^k conj): K0^2 = N6 I, rho(S)^2=-I
P('K0 symmetric, tr K0 = 0, K0^2 = +N6 I  vs  any g with tr rho(g)=0: rho(g)^2 = -I ; c^2*(-1) = N6 needs c = sqrt(-N6)')
P('  -> projectively K0 ~ an element X with X^2 = scalar, det X/scalar^2 = -1 : an "orientation-reversing" involution, not a braid')
# reducibility at N6 = 0 (t = -q, q primitive 6th root of 1 <=> t^2+t+1 = 0)
w0 = sp.Matrix([1, -d])
v = K0[:, 0]   # image of K0 (rank 1 when N6=0); K0 e1 = (d,1)
for name, r in [('T', rT), ('S', rS)]:
    img = r*v; det = sp.factor(sp.simplify(img[0]*v[1] - img[1]*v[0]))
    P(f'det(rho({name}) K0e1, K0e1) =', det, ' (divisible by N6 => line Im K0 invariant when N6=0)')
P('N6 in terms of t=-u^2:', sp.factor(sp.simplify(N6.subs(u, sp.sqrt(-t)))), ' i.e. Phi3(t)/(-t)')
# Squier form: F (germination mirror) and Omega = F^-T S^-1
F = sp.Matrix([[1, -d], [d, 1]])
bar = lambda M: M.subs(u, 1/u)
for name, r in [('T', rT), ('S', rS)]:
    P(f'bar(rho({name})) F == F rho({name}):', z(bar(r)*F - F*r))
Om = S(F.T.inv()*rS.inv())
P('Omega = F^-T S^-1 =', Om.tolist())
P('bar(Omega)^T == Omega ?', z(bar(Om).T - Om), '; == -Omega ?', z(bar(Om).T + Om))
for name, r in [('T', rT), ('S', rS)]:
    P(f'bar(rho({name}))^T Omega rho({name}) == Omega :', z(bar(r).T*Om*r - Om))
open('s1_burau.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
