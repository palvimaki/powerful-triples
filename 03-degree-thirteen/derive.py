import sympy as s
t,b,c,d=s.symbols('t b c d')
k=1+2*b-2*c
P=s.expand(t*(t-c)**2-(t-1)*(t-b)**2)
A=s.expand(t*P-k*(t-1)*(t-d)**2)
D=s.expand(t*t*P*(t-c)**2-(t-1)*(t-b)**2*A)
g=s.cancel(D.coeff(t,5)/(3*k))
h=s.cancel(D.coeff(t,4)/(3*k)-g*g)
eqs=[s.discriminant(A,t)] + [s.factor((D-k*(t*t+g*t+h)**3).expand().coeff(t,i)) for i in [3,2,1,0]]
eqs[4]=s.cancel(eqs[4]/k)
eqs=[s.Poly(eq,b,c,d,domain=s.QQ).clear_denoms(convert=True)[1].as_expr() for eq in eqs]
