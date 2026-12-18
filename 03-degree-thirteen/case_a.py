import sympy as sp
t,s,c=sp.symbols('t s c')
A=t*(t-c+1)**2
C=t*(t-c)**2
p=s/2-1
q=c-sp.Rational(1,2)
B=(p*t+q)**2/s
D=-((p-s)*t+q)**2/s
P=A+B
assert sp.cancel(P+D-C)==0
N=sp.expand(P*C-B*D)
g=N.coeff(t,5)/3
h=N.coeff(t,4)/3-g*g
E=sp.expand(N-(t*t+g*t+h)**3)
eqs=[sp.fraction(sp.factor(E.coeff(t,i)))[0] for i in [3,2,1]]
R, S = [sp.Poly(sp.resultant(eqs[0], e, s), c, domain=sp.QQ) for e in eqs[1:]]
assert R.gcd(S).is_one
print("Five points, first arrangement. Coprime resultants of degrees", R.degree(), S.degree())
