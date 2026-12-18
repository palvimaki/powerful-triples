"""Independent finite checks for the proof draft. Python 3 and SymPy."""
from itertools import product, combinations
from math import isqrt, prod
from fractions import Fraction as Q
import sympy as s
import runpy

print("SymPy",s.__version__)
a,b,c,u,v,w=s.symbols('a b c u v w')
# Frame change y -> a y, first two derivatives of a are b and c.
# Parameter derivative D -> u D, with u'=v.
frame=s.Matrix([[a,0,0],[b,a,0],[c,2*b,a]])
parameter=s.Matrix([[1,0,0],[0,u,0],[0,u*v,u**2]])
assert (parameter*frame).det()**2==a**6*u**6
print("Squared Wronskian frame and parameter exponents pass")

# Taylor series in z^(1/2), using doubled exponents.
def determinant_expansion(cols):
    result={}
    for (i,p),(j,q),(k,r) in product(*[list(t.items()) for t in cols]):
        factor=p*q*r*(j-i)*(k-i)*(k-j) # Eight times the determinant.
        result[i+j+k-6]=result.get(i+j+k-6,0)+factor
    return min((l for l in result if result[l]),default=float('inf'))

checks=0
for js in product(range(11),repeat=3):
    if min(js)>0 and 1 in js: continue
    fs=[{j+2*h:(2+i)**h for h in range(5)} for i,j in enumerate(js)]
    order=determinant_expansion(fs)  # order in z of the square
    bound=-3 if 1 in js else -1 if 3 in js else 0
    assert order>=bound,(js,order,bound)
    checks+=1
print("Shared zero and pole examples pass",checks)
for m in range(1,81):
    base={0:1,2:7,4:2}
    fs=[base.copy() for i in range(3)]
    for i in (1,2):
        fs[i][2*m]=fs[i].get(2*m,0)+i
        fs[i][2*m+2]=fs[i].get(2*m+2,0)+i*i
    assert determinant_expansion(fs)==4*m-4
print("Contact orders 1 through 80 pass")

d,k,m,t,l,p,q=s.symbols('d k m t l p q')
weak=4*k*(m-1)-(3*d-6*t+3*l+3*p+q)
strong=4*m*t-3*(d+l)-3*p-q
assert s.expand(weak-strong-4*(m-1)*(k-t)-2*t)==0
bound=4*k*(m-1)-(3*d-12+3*(4-2*t+l/2))
assert s.expand(bound-(4*m*t-3*(d+l))-(2*k+(4*m-6)*(k-t)+3*l/2))==0
assert s.expand(4*m*k-3*d-6*(2*(k-t)+l/2)-(4*m*t-3*(d+l))-4*(m-3)*(k-t))==0
print("Algebra in sections 5 and 6 passes")
pairs=[(e,D,(D-e)//2,D-4*e+4) for e in range(1,60) for D in range(4*e+1,5*e-1) if (D-e)%2==0]
assert pairs[0]==(3,13,5,5)
print("First degree possibilities (e,D,m,minimum count of triple roots)",pairs[:6])

def examples(parts,N):
    assert parts[-1]==1 and len(parts)==len(set(parts))
    coeff=[j**5 for j in parts[:-1]]
    seen={}
    for j in range(N**len(coeff)+1):
        ps=[isqrt((j*N)**2//c) for c in coeff]
        box=tuple(p%N for p in ps)
        if box not in seen:
            seen[box]=(j,[p//N for p in ps])
            continue
        i,earlier=seen[box]
        q=j-i
        other=[p//N-a for p,a in zip(ps,earlier)]
        assert all(x>0 for x in other)
        for x,c in zip(other,coeff):
            assert c*(x*N-1)**2 < (q*N)**2 < c*(x*N+1)**2
        numbers=sorted([q*q]+[c*x*x for c,x in zip(coeff,other)])
        assert len(set(numbers))==len(parts)
        for X in numbers:
            assert all(e not in (1,3) for e in s.factorint(X).values())
        print("r =",len(parts),"N =",N,"q =",q,"entries =",numbers,"width =",numbers[-1]-numbers[0])
        return
    raise AssertionError
examples([2,3,1],64)
examples([2,3,5,1],32)
examples([2,3,5,6,1],16)
runpy.run_path("resultant.py")
print("All finite checks passed. They do not prove the infinite results.")
