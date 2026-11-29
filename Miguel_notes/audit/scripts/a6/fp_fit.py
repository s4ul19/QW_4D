import numpy as np
from walk import *
rng = np.random.default_rng(5)
pts = rng.uniform(0, 2*np.pi, (400, 2))
y = np.array([4*(1-Lsw(Dg(a,b)@Fp@Dg(a,b))) for a,b in pts])
basis=[]; names=[]
for j in range(-4,5):
    for k in range(-4,5):
        if (j,k) < (0,0): continue
        basis.append(np.cos(j*pts[:,0]+k*pts[:,1])); names.append(f"cos({j}a+{k}b)")
        if (j,k)!=(0,0):
            basis.append(np.sin(j*pts[:,0]+k*pts[:,1])); names.append(f"sin({j}a+{k}b)")
A=np.array(basis).T
c,res,_,_=np.linalg.lstsq(A,y,rcond=None)
print("resid", np.abs(A@c-y).max())
for n,v in zip(names,c):
    if abs(v)>1e-9: print(n, round(v,10))
