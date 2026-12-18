"""Independent enumeration centered on 27b^2. No floating point arithmetic."""
from math import isqrt
from pathlib import Path
from itertools import product

def near(y,d):
    k=isqrt(y//d)
    return d*k*k,d*(k+1)*(k+1)

def enumerate_triples(X,W):
    for b in range(max(1,isqrt((X-W)//27)),1+isqrt(2*X//27)):
        y=27*b*b
        if y<X-W:continue
        for x,z in product(near(y,1),near(y,8)):
            if X<=max(x,y,z)<=2*X and max(x,y,z)-min(x,y,z)<=W:
                yield tuple(sorted([x,y,z]))

for name in ['count','count-wider']:
    rows=Path(name+'.txt').read_text().splitlines()[2:]
    for row in rows:
        X,W,n=map(int,row.split()[:3])
        assert W<isqrt(X-2*W)
        # Within range, x^2 and 8a^2 have spacing above 2W. At most one of each fits.
        results=list(enumerate_triples(X,W))
        assert len(set(results))==len(results)==n
        print(name,X,W,n,"pass")
    Path(name+"-largest.csv").write_text("A,B,C,H\n"+"".join(f"{a},{b},{c},{c-a}\n" for a,b,c in sorted(results)))
print("All 14 counts confirmed.")
