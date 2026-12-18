"""Direct identity check with integer arithmetic. No computer algebra required."""
from pathlib import Path
from math import lcm
from fractions import Fraction

# A polynomial is a dict from exponent tuples for b,c,d,t to integer coefficients.
class Polynomial(dict):
    def __init__(self, data):
        if isinstance(data, int):
            data = {(0,0,0,0): data}
        super().__init__((m,a) for m,a in data.items() if a)
    def __add__(self, other):
        result = self.copy()
        for m,a in Polynomial(other).items():
            result[m] = result.get(m, 0) + a
        return Polynomial(result)
    __radd__ = __add__
    def __mul__(self, other):
        result = {}
        other = Polynomial(other)
        for m,a in self.items():
            for n,b in other.items():
                key = tuple(x+y for x,y in zip(m,n))
                result[key] = result.get(key, 0) + a*b
        return Polynomial(result)
    __rmul__ = __mul__
    def __neg__(self):
        return (-1)*self
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return other + (-self)
    def __pow__(self, n):
        value = Polynomial(1)
        for i in range(n):
            value = value*self
        return value
    def coeff(self, n):
        return Polynomial({(a,b,c,0):v for (a,b,c,u),v in self.items() if u==n})

def check(statement, message):
    if not statement:
        raise ArithmeticError(message)

b,c,d,t = (Polynomial({tuple(int(i==j) for i in range(4)):1}) for j in range(4))
k = 1+2*b-2*c
P = t*(t-c)**2-(t-1)*(t-b)**2
A = t*P-k*(t-1)*(t-d)**2
N = (t*P)*(t*(t-c)**2)-A*((t-1)*(t-b)**2)
check(N.coeff(6)==k, "leading term")
# u=3g, v=9h. Check both coefficients by direct multiplication.
u = -2*c-2*d-1
v = -3*b*b+12*b*d+2*c*c-8*c*d-4*c-d*d+8*d+2
R = 729*N-k*(9*t*t+3*u*t+v)**3
check(all(m[3]<4 for m in R), "top three coefficients")
E0 = A.coeff(1)**2-4*A.coeff(0)*A.coeff(2)
# 729 E_i equals scale[i] R_(4-i) for 1 <= i <= 3.
# R_0 = k E_4 and N_0 = k b^2 d^2.
E4 = 729*b**2*d**2-v**3
check(k*E4==R.coeff(0), "constant coefficient")
scaled = [729*E0,27*R.coeff(3),9*R.coeff(2),81*R.coeff(1),729*E4]

import json
rows = json.loads(Path(__file__).with_name("identity.json").read_text())
terms = [(i,tuple(m)+(0,),Fraction(a)) for i,m,a in rows]
denom = lcm(*(a.denominator for _,_,a in terms))
M = [Polynomial(0) for _ in range(5)]
for i,m,a in terms:
    check(0<=i<5 and len(m)==4 and min(m)>=0, "term format")
    M[i] += Polynomial({m:a.numerator*(denom//a.denominator)})
total = sum(x*y for x,y in zip(M,scaled))
check(total==729*denom*d**3, "polynomial identity")
print("Five points, second arrangement.",len(rows),"terms verified. The sum is exactly d^3.")
