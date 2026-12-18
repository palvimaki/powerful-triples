from sympy import symbols, expand, cancel, resultant, diff
a,b,c,x,y,z,u,s,t,h,r=symbols('a b c x y z u s t h r')
def R(a,b,c,x,y,z):
    return (a*z-x*c)**2-(a*y-x*b)*(b*z-y*c)
def Q(a,b,c):
    return a*u*u+b*u+c
assert expand(R(a,b,c,x,y,z)-resultant(Q(a,b,c),Q(x,y,z),u))==0
def change(a,b,c):
    return (s*a,s*(b*r-2*h*a),s*(a*h*h-b*r*h+c*r*r))
assert expand(R(*change(a,b,c),*change(x,y,z))-s**4*r**4*R(a,b,c,x,y,z))==0
f,g,v,w=symbols('f g v w')
assert cancel((v+w-(u+v/f)*(f+g))**2/(f+g)-(v-(u+v/f)*f)**2/f - (g*u**2-2*(w-v*g/f)*u+(w-v*g/f)**2/(f+g)))==0
print('Quadratic resultant, gauge and coordinate scaling, shifted coefficients PASS')
def valuation(p):
    p=cancel(p)
    if p==0: return float('inf')
    A,B=p.as_numer_denom()
    return min(i[0] for i in A.as_poly(t).monoms())-min(i[0] for i in B.as_poly(t).monoms())
def row(F):
    return (F,-2*diff(F,t),diff(F,t)**2/F)
def sub(F,G):
    return [i-j for i,j in zip(row(F),row(G))]
for m in range(1,10):
    F=1+3*t
    G=F+t**m
    H=F+t**m*(2+t)
    v=valuation(R(*sub(G,F),*sub(H,F)))
    assert v>=5*m-3
    print(m,v)
F=(t+2)**2
G=(t+3)**2
H=(t+4)**2
assert cancel(R(*sub(G,F),*sub(H,F)))==0
print('Square case PASS')
