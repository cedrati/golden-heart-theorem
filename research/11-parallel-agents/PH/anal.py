import pickle,sys
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
o=pickle.load(open(sys.argv[1],'rb'))
z=[x for x in o if x['d2']==0]; nz=[x for x in o if x['d2']!=0]
print(sys.argv[1],'total',len(o),' d2=0:',len(z),' dont D3=D4=D5=0:',sum(x['D3']==0 and x['D4']==0 and x['D5']==0 for x in z))
print(' d2!=0 mais D3=0:',sum(x['D3']==0 for x in nz),'  d2!=0 mais D4=0:',sum(x['D4']==0 for x in nz))
g3=0;g2=0
for x in nz:
    n=x['n']; v=n*n*x['D3']; assert v.denominator==1; g3=gcd(g3,int(v)); g2=gcd(g2,int(x['d2']))
print(' gcd(n^2 D3) =',g3,' gcd(d2)=',g2)
# joint residues of L=d2/240, M=n^2D3/1440 mod p
for p in (2,3,5,7,11,13):
    C=Counter(); 
    for x in nz:
        n=x['n']; L=int(x['d2'])//240; Mv=int(n*n*x['D3'])//1440
        C[(L%p,Mv%p)]+=1
    miss=[(i,j) for i in range(p) for j in range(p) if C[(i,j)]==0]
    print('  p=%d cellules vides:'%p, miss if len(miss)<15 else len(miss))
