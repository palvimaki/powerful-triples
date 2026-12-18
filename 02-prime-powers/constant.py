from mpmath import mp
mp.dps=35
u,v,w=[mp.zeta(3*i/2)/mp.zeta(3*i) for i in [1,2,3]]
print("S_1, S_2, S_3:",u,v,w)
print("Lower bound constant",3*(1-1/mp.sqrt(2))/4*(u**3-3*u*v+2*w)/6)
