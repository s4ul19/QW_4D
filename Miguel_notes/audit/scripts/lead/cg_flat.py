import numpy as np
exec(open('ch1_checks.py').read().split("G=0.5")[0])
def CG(t):
    c,s=np.cos(t),np.sin(t)
    return 0.5*np.array([[-c,c,1+1j*s,1-1j*s],[c,-c,1-1j*s,1+1j*s],[1+1j*s,1-1j*s,-c,c],[1-1j*s,1+1j*s,c,-c]])
for Nx,Ny in [(7,5),(6,4),(6,3),(9,6),(8,4)]:
    S,*_=ops(Nx,Ny); N=Nx*Ny
    for t in [0.3,1.2]:
        w=np.linalg.eigvals(S@np.kron(np.eye(N),CG(t)))
        print(Nx,Ny,t,'n(+1)',np.sum(np.abs(w-1)<1e-7),'n(-1)',np.sum(np.abs(w+1)<1e-7))
