import sys,pickle,math
g,allv=pickle.load(open(sys.argv[1],'rb'))
B=int(sys.argv[2])
vals=set(abs(v)//g for v,*_ in allv if abs(v)//g<=B)
pos=set(v//g for v,*_ in allv if 0<v//g<=B); neg=set(-v//g for v,*_ in allv if 0<-v//g<=B)
print('n distinct |val|<=B',len(vals),'pos',len(pos),'neg',len(neg),'pos==neg?',pos==neg)
def issq(a,n):
    a%=n
    return any((x*x-a)%n==0 for x in range(n))
good=[]
for D in range(-3000,3001):
    if D%4 not in (0,1) : continue
    if all(issq(D,4*n) for n in vals if n>0):
        nonv=[n for n in range(1,B+1) if n not in vals and issq(D,4*n)]
        good.append((D,len(nonv)))
print(sorted(good,key=lambda t:t[1])[:20])
