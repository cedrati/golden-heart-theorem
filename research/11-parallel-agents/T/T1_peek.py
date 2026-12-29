from tlib import *
from collections import Counter
for w in [(1,9,11,2,2),(1,3,3)]:
    T=triples(w,30)
    print(w,len(T)); 
    for t in T[:12]: print(t['e'],t['N'],t['cp'],'n',t['n'],'a',t['a'],'b',t['b'],'A',t['A'],'B',t['B'])
