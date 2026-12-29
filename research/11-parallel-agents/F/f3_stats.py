"""Un invariant de groupe de classes predit-il GIVES / NONE / OPEN ? (1309 classes)"""
from flib import *
from collections import Counter
L=[x.rstrip('\n').split('\t') for x in open('f1_census.tsv')][1:]
feat=Counter()
def princ_genus(g): return all(x==0 for x in eval(g))
for x in L:
    m,w,st,cont,DE,h,cyc,v,o,g,_=x
    o=int(o); cyc=eval(cyc)
    feat[('ordre<=2',o<=2,st)]+=1
    feat[('genre principal',princ_genus(g),st)]+=1
    feat[('contenu',cont,st)]+=1
    feat[('principale',o==1,st)]+=1
    feat[('ordre impair',o%2==1,st)]+=1
for k in sorted(feat): print(k,feat[k])
