"""Exact checks for the degree-nine proposition. Requires SymPy."""
from itertools import combinations
import sympy as sp

x, y, z, t, u = sp.symbols("x y z t u")
half, third = sp.Rational(1,2), sp.Rational(1,3)

def series(expr, power):
    # For A=f**power equate coefficients in f A' = power f' A.
    f = sp.Poly(expr, z)
    assert f.nth(0) == 1
    a = [sp.Integer(1)]
    for i in range(1,7):
        a.append(sp.expand(sum(f.nth(j)*a[i-j]*(j*(power+1)-i)
                               for j in range(1,i+1))/i))
    return a

def num(e):
    p,q = sp.fraction(sp.factor(e))
    assert q.is_number
    return p

def common(es):
    return sp.gcd_list([num(e) for e in es])

def proportional(f,g):
    assert f != 0 and sp.cancel(f/g).is_number

def minors(a,r,indices):
    return [num(sp.Matrix([[a[i-j] for j in range(r+1)] for i in rows]).det())
            for rows in combinations(indices,r+1)]

def rational_test(es, remove, degree, prime):
    h = common([sp.resultant(es[0], e, y) for e in es[1:3]])
    g = sp.Poly(h,x,domain=sp.QQ).exquo(sp.Poly(remove,x,domain=sp.QQ))
    core = g.clear_denoms(convert=True)[1].primitive()[1]
    assert core.degree() == degree and sp.isprime(prime)
    assert core.LC()%prime and all(core.eval(a)%prime for a in range(prime))
    print("Rational test. Removed",remove,"remaining degree",degree,"no root modulo",prime)

a = series((1-z)*(1+x*z+y*z**2)**3, half)
es = minors(a,1,[4,5,6])
rational_test(es, (x+1)**20, 9, 13)
proportional(common([e.subs(x,-1) for e in es]), y**4)

a = series((1-z)*(1-y*z)**2*(1-x*z), third)
# Divide the series by 1-x*z.
for j in range(1,7):
    a[j] = sp.expand(a[j]+a[j-1]*x)
rational_test(minors(a,2,[3,4,5,6]), x**24, 26, 11)

def J(f):
    a = series(f,half)
    return sp.factor(sum(a[6-i]*sp.binomial(half,i)*(-x)**i for i in range(7)))

a = series((1-z)**3,half)
sol = sp.solve([a[i]+x*a[i-1]+y*a[i-2] for i in [5,6]], [x,y], dict=True)
assert sol == [{x:-sp.Rational(5,6),y:sp.Rational(1,8)}]
f = (1-u*z)*(1-z)**3*(1-5*z/6+z*z/8)**2
W = num(sp.cancel(J(f)/(x-u)**2))
proportional(common([sp.resultant(W,W.diff(x,i),x) for i in (1,2)]), u**2)
proportional(common(series(f,half)[5:7]), u*(u-1)**3)
proportional(common(series(f,third)[4:7]), 1)
a, b = series(f,third), series(1-x*z,-2*third)
es = [num(sum(a[i-j]*b[j] for j in range(i+1))) for i in (3,4,5,6)]
proportional(common([sp.resultant(es[0],e,x) for e in es[1:]]), (24*u**2-20*u+3)**2)
print("S and A. All four tests verified.")

a = series(1+x*z+y*z**2+z**3,3*half)
basis = sp.groebner(a[5:7],y,x,order="lex",domain=sp.QQ)
for g in (3*x**3-32,8*y-5*x**2):
    assert basis.reduce(g)[1] == 0
f = (1+z+5*z**2/8+3*z**3/32)**3
quartic = 12*x**4+24*x**3+30*x**2+20*x+9
proportional(J(f), x*x*quartic)
assert quartic.subs(x,0) != 0 and sp.discriminant(quartic,x) != 0
print("C and two S. One double root.")

j = sp.expand(sp.binomial(half,6)*x**3*(x-1)**3)
F = sum(j.coeff(x,i)*z**(6-i)/((-1)**i*sp.binomial(half,i)) for i in range(7))
P = sum(sp.expand(F**2).coeff(z,i)*t**(9-i) for i in range(7))
Q = sp.div(P,(t-u)**3,t)[0]
D = sp.discriminant(Q,t)
proportional(common([D,D.diff(u)]), u**2*(u-1)**2)
print("Two T and A. Common divisor verified.")
