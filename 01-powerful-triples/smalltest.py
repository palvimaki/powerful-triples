"""Cross-check a short run by prime exponents, without the square times cube method."""
from fractions import Fraction
from subprocess import check_output
import re
from math import isqrt
n=500000
good=bytearray([1])*(n+1)
prime=bytearray([1])*(n+1)
for p in range(2,n+1):
    if not prime[p]: continue
    for j in range(p,n+1,p):
        if j>p: prime[j]=0
        if j%(p*p): good[j]=0
nums=[k for k in range(1,n+1) if good[k]]
records=[]
best=None
hits=0
for a,b,c in zip(nums,nums[1:],nums[2:]):
    score=Fraction((c-a)**5,a)
    if score<1: hits+=1
    if best is None or score<best or score<1:
        records.append((a,b,c))
        if best is None or score<best: best=score
log=check_output(['./checked',str(n)],text=True)
assert f"Through {n} Count {len(nums)} Hits {hits} " in log
assert records==[tuple(map(int,m)) for m in re.findall(r'Record or hit (\d+) (\d+) (\d+)',log)]
print("Prime-exponent check PASS",n,len(nums),hits,len(records))
a,b,c=3**4*11**3*991**2, 2**3*29**2*3967**2, 11**2*13**2*173**3
assert (a,b,c)==(105879134691,105879134792,105879134933)
assert 160**5<a<=161**5 and (c-a)**5==829997587232
assert a>0 and b-a==101 and c-a==242
print("Record check PASS",a,b,c)
