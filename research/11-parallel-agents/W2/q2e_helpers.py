# Q2e : (i) entrelacement des points fixes de X et G (axes secants ou disjoints) ;
# (ii) coeurs (minimum de n le long de l'orbite G^j X G^-j) des familles des jumelles et du temoin ;
# (iii) transport P G P^-1 d'une pompe du temoin par les conjugateurs P (denominateurs).
import sys,math; sys.path.insert(0,'.')
from w2lib import *
from fractions import Fraction as Fr
def fix(A):
    a,b,c,d=A; disc=(a+d)**2-4*det(A); s=math.sqrt(disc)
    return sorted([(a-d+s)/(2*c),(a-d-s)/(2*c)])
def inter(X,G):
    x1,x2=fix(X); g1,g2=fix(G)
    return (x1<g1<x2)!=(x1<g2<x2)
