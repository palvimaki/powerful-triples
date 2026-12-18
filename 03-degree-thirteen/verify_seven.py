"""Exact check of the two minors for seven odd roots."""
import sympy as sp

k, z = sp.symbols("k z")
def jets(v):
    return 2*(1-v)/3, (1-v)*(v+5)/9

A, B = jets(k**3)
C, D = [sp.cancel(k*k*x) for x in jets(1/k**3)]
M = 1-k*k
E = sp.factor(M*M+A*C)
assert sp.cancel(E+(k-1)**4*(4*k**2+7*k+4)/(9*k)) == 0
J = sp.Matrix([[M,C],[-A,M]])*sp.Matrix([[-A,D],[-B,C]])
P, Q = [], []
for i in range(2):
    col = [E*(1-i),J[0,i],J[1,i],E*i]
    q = [sp.cancel(g*k**(1+3*i)/(k-1)**4) for g in col]
    p = [q[0],sp.cancel(q[1]+A*q[0]),sp.cancel(k*k*q[2]+C*q[3]),k*k*q[3]]
    assert sp.cancel(p[2]-q[2]-A*q[1]-B*q[0]) == 0
    assert sp.cancel(p[1]-k*k*q[1]-C*q[2]-D*q[3]) == 0
    P.append(sum(g*z**j for j,g in enumerate(p)))
    Q.append(sum(g*z**j for j,g in enumerate(q)))

def cub(U,i):
    return U[0]**(3-i)*U[1]**i
cols = []
for i in range(4):
    R = sp.Poly((1-z)**2*cub(P,i)-(1-k**3*z)**2*cub(Q,i),z)
    assert R.degree() <= 8 and all(R.nth(j)==0 for j in range(3))
    cols.append([R.nth(j) for j in range(3,9)])
H = sp.Matrix(cols).T
def minor(row):
    return sp.Poly(H[[0,1,2,row],:].det(method="domain-ge"),k,domain=sp.QQ)
G = minor(3).gcd(minor(4)).monic()
expected = (k-1)**24*(k*k+k+1)**3*(4*k*k+7*k+4)**6
assert G == sp.Poly(expected,k,domain=sp.QQ).monic()
print("Seven points. Common divisor verified:",sp.factor(G.as_expr()))
