from derive import *
from flint import fmpz_mat, nmod_mat
def monomials(M):
 return [(i,j,k-i-j) for k in range(M+1) for i in range(k+1) for j in range(k+1-i)]
def pivots(matrix):
 r,rank=matrix.rref()
 return [next(i for i in range(r.ncols()) if r[j,i]) for j in range(rank)]
equations=[s.Poly(eq,b,c,d,domain=s.ZZ) for eq in eqs]
for N in range(8,15):
 mon=monomials(N)
 ix={t:i for i,t in enumerate(mon)}
 cols=[(j,m) for j,f in enumerate(equations) for m in monomials(N-f.total_degree())]
 values=[[0]*len(cols) for _ in mon]
 for n,(j,(x,y,z)) in enumerate(cols):
  for (i,u,v),val in equations[j].terms():
   values[ix[x+i,y+u,z+v]][n]=int(val)
 target=[[int(m==(0,0,3))] for m in mon]
 A=nmod_mat(values,1009)
 rank=A.rank()
 rank2=nmod_mat([x+y for x,y in zip(values,target)],1009).rank()
 print(N,len(mon),len(cols),rank,rank2,flush=True)
 if rank==rank2:
  piv=pivots(A)
  short=[[row[j] for j in piv] for row in values]
  rows=pivots(nmod_mat(short,1009).transpose())
  B=fmpz_mat([short[i] for i in rows])
  X=B.solve(fmpz_mat([target[i] for i in rows]))
  assert fmpz_mat(short)*X==fmpz_mat(target)
  import json
  terms=[[*cols[j],str(X[i,0])] for i,j in enumerate(piv) if X[i,0]]
  print('proof',len(terms),max(len(t[-1]) for t in terms),flush=True)
  open('identity.json','w').write(json.dumps(terms))
  break
