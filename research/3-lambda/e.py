from c import *
def Jv(a,n):
    d=pow(a,-1,n); g=(a,(a*d-1)//n,n,d); o=[]
    for u,ui,di in CU:
        D=(u-ui)%P; M=rho(g,(u,ui,di)); M2=rho(g,(ui,u,(P-di)%P)); o.append((M[2]-D*M[3])*(M2[2]+D*M2[3])%P)
    return o
print('943 : JJ_ egal pour 173,196 :',Jv(173,943)==Jv(196,943),'; 168,332 :',Jv(168,943)==Jv(332,943),'; temoin 173,197 :',Jv(173,943)==Jv(197,943))
