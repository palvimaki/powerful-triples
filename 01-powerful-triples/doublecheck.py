from math import isqrt
n=(1<<64)-1
r=round(n**(1/3))
while r**3>n:r-=1
while (r+1)**3<=n:r+=1
# Inclusion-exclusion using square factors via the Moebius function.
mu=[1]*(isqrt(r)+1)
for p in range(2,len(mu)):
    if all(p%k!=0 for k in range(2,isqrt(p)+1)):
        for y in range(p,len(mu),p): mu[y]*=-1
        for y in range(p*p,len(mu),p*p): mu[y]=0
total=0
for i in range(1,len(mu)):
    if mu[i]:
        b=n//i**6
        total+=mu[i]*sum(isqrt(b//(j*j*j)) for j in range(1,1+r//(i*i)))
print(r,total)
assert total==9330124695
print(242**5)
