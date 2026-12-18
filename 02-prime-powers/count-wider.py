"""Exact counts for b=1,2,3, interval width X^(5/12), and X=2^(6j)."""
from math import isqrt, sqrt
from itertools import product
def ceilroot(k):
    return isqrt(k-1)+1
def choices(c,X,H):
    return [c*i*i for i in range(ceilroot((X-H+c-1)//c),isqrt(2*X//c)+1)]
def count(X,H):
    result=0
    for q in range(ceilroot(X-H),isqrt(2*X)+1):
        a=q*q
        # The interval [a-H,a+H] has at most one multiple of c times a positive square here.
        i=ceilroot((a-H+7)//8)
        b=8*i*i
        if b>a+H: continue
        j=ceilroot((a-H+26)//27)
        c=27*j*j
        C=max(a,b,c)
        if X<=C<=2*X and C-min(a,b,c)<=H:
            result+=1
    return result
K=3/(8*sqrt(8*27))*2*(1-1/sqrt(2))
print("K",K,"; entries are q^2,8a^2,27b^2")
print("X width count prediction ratio")
for j in range(2,9):
    X=2**(6*j)
    H=isqrt(2**(5*j))
    assert H**12<=X**5<(H+1)**12 and isqrt(X-H)>H
    actual=count(X,H)
    if j<=3:
        direct=sum(X<=max(g)<=2*X and max(g)-min(g)<=H for g in product(*(choices(c,X,H) for c in (1,8,27))))
        assert actual==direct
    prediction=K*(2**(2*j))
    print(X,H,actual,round(prediction,4),round(actual/prediction,4))
