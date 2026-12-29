from fractions import Fraction as F
def S22i(a,c):
    tot=0
    for j in range(c):
        s=(a*j)%c; tot+=(6*j*j-6*j*c+c*c)*(6*s*s-6*s*c+c*c)
    return F(tot,36*c**4)
