from fractions import Fraction as F
from itertools import combinations,product
from math import comb
# Independent vertex enumeration in the 5D local matching polytope. Variables x,x',y,y',z.
ineq=[[1,1,0,0,0,1],[0,0,1,1,0,1],[0,0,0,0,1,1],[1,0,1,0,1,2],[0,2,1,0,0,1],[0,0,0,2,1,1]]
ineq += [[-int(i==j) for j in range(5)]+[0] for i in range(5)]
def vertex(rows):
 A=[list(map(F,r)) for r in rows]
 for k in range(5):
    piv=next((i for i in range(k,5) if A[i][k]),None)
    if piv is None:return None
    A[k],A[piv]=A[piv],A[k]
    A[k]=[e/A[k][k] for e in A[k]]
    for i in range(5):
        if i!=k:A[i]=[a-A[i][k]*b for a,b in zip(A[i],A[k])]
 return tuple(r[-1] for r in A)
V=set()
for rows in combinations(ineq,5):
 v=vertex(rows)
 if v and all(sum(x*y for x,y in zip(v,r))<=r[-1] for r in ineq):V.add(v)
def eligible(v,R):
 x,b,y,c,z=v
 A=x+y+z==2;B=2*b+y==1;C=2*c+z==1
 return ((x==1 or A or R) and (x+b==1 or (B and y==0)) and (y==1 or (A and x==0) or B) and (y+c==1 or (C and z==0)) and (z==1 or (A and x+y==0) or C))
solution=tuple(F(i,7) for i in (6,1,5,2,3))
for R in (False,True):
 W={v for v in V if eligible(v,R)}
 if not R:assert W=={solution}
 assert max(v[0] for v in W)==F(6,7) and {v for v in W if v[0]==F(6,7)}=={solution}
 print('Vertices',len(V),'R allowed',R,len(W),'max x',max(v[0] for v in W))
def tail(m,p,a):
 return sum(comb(m,i)*p**i*(1-p)**(m-i) for i in range(m+1) if abs(i-a)>1)
O={};B={};C={}
for s in range(3,14):
 O[s]=max(tail(m,F(1,m),1) for m in range(1,s+1))
 if s<4:continue
 B[s]=max(tail(m,F(a,m),a) for m in range(1,s+1) for a in range(m+1))
 C[s]=max(tail(m,F(1,2),k-u) for m in range(s+1) for k in range(2,s-1) for u in range(s+1-m) if int(m>0)<=3*k-2*u-m<=s-int(m>0))
# DP. Extra budget used, size >=5 attained, and coin bound -> largest independent sum
for n in [11,12,13]:
 for two in [True,False]:
    best=0
    for o in range(6,n+1):
        cap=o-(5 if two else 6)
        for b in range(n-o+1):
            dp={(0,False,F(0)):F(0)}
            for i in range(b+o):
                tmp={}
                for (e,large,c),v in dp.items():
                    for j in range(cap-e+1):
                        if i<b:
                            k=e+j,large or j>0,c+C[4+j];a=B[4+j]
                        else:k=e+j,large,c;a=O[3+j]
                        tmp[k]=max(tmp.get(k,0),v+a)
                dp=tmp
            for (_,large,c),v in dp.items():
                if not two or large:best=max(best,min(c,v) if two else v)
    expected = {11:(F(737,864),F(61,72)),12:(F(845,864),F(35,36)),13:(F(953,864),F(79,72))}
    assert best == expected[n][0 if two else 1]
    print(n,two,best)


