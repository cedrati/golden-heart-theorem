"""Piste K : bibliotheque. Importe ../C/lib.py (rho, M, v_c, D_c)."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','C'))
from lib import *   # L, ONE, ZERO, U, UI, DEL, rho, mm, mv, det2, S, K0, gmat, Mof, Eof, cprime, vc, Dc, im, W
def inv(g): a,b,c,d=g; return (d,-b,-c,a)
def til(g): a,b,c,d=g; return (d,c,b,a)
ST=im((0,-1,1,0),(1,1,0,1))
def Jw(g):
    R=rho(g); w=[ONE,-DEL]; return R[1][0]*w[0]+R[1][1]*w[1]
def Sig(g): return rho(g)[1][0]
