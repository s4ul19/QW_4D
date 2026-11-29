import numpy as np, sys
sys.path.insert(0,'.')
exec(open('ch1_checks.py').read().split("G=0.5")[0])
def CG(t):
    c,s=np.cos(t),np.sin(t)
    return 0.5*np.array([[-c,c,1+1j*s,1-1j*s],[c,-c,1-1j*s,1+1j*s],[1+1j*s,1-1j*s,-c,c],[1-1j*s,1+1j*s,c,-c]])
rng=np.random.default_rng(3)
Nx,Ny=19,13
S,Px,Py,J,P0=ops(Nx,Ny); N=Nx*Ny
def nipr(C):
    U=S@np.kron(np.eye(N),C); w,v=np.linalg.eig(U)
    P=(np.abs(v)**2).reshape(N,4,-1).sum(1)
    return N*(P**2).sum(0), w
for t in [np.pi/4, np.pi/2]:
    C=CG(t); print('theta',t,'unitary',np.allclose(C@C.conj().T,np.eye(4)),'symmetric',np.allclose(C,C.T),'real',np.allclose(C.imag,0))
    x,w=nipr(C); ph=np.angle(w); mask=(np.abs(np.abs(ph)-np.pi)>1e-6)&(np.abs(ph)>1e-6)
    print('  mean N*IPR (non-flat)',x[mask].mean(),'median',np.median(x[mask]), 'n flat', (~mask).sum())
Z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); V,_=np.linalg.qr(Z)
x,_=nipr(V@V.T); print('random symmetric coin mean N*IPR',x.mean())
x,_=nipr(V); print('random CUE coin mean N*IPR',x.mean())
