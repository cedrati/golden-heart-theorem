\\ classes d'ideaux de Q(sqrt 153665) : formes du temoin, des jumelles, et premiers lies aux invariants de pompe
D=153665; K=bnfinit(x^2-D,1); print("Cl = ",K.cyc," h=",K.no);
id(a,b)=idealhnf(K,abs(a),(-b+x)/2);
cw=bnfisprincipal(K,id(-226,321),0); ct=bnfisprincipal(K,id(-259,183),0);
print("temoin [-226,321,56] -> ",cw,"   jumelles [-259,183,116] -> ",ct);
pr(p)=my(P=idealprimedec(K,p)); vector(#P,i,[P[i].f,bnfisprincipal(K,P[i],0)]);
foreach([2,3,5,7,11,13,17,37,73,79,181,269,401,421,2281,1987,23,83],p,print(p," : ",pr(p)));
