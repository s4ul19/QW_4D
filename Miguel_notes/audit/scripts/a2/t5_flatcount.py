import numpy as np
from walk import walk
for Nx,Ny in [(9,7),(8,6),(10,10),(20,15),(2,2),(3,2)]:
    ev=np.linalg.eigvals(walk(Nx,Ny)); N=Nx*Ny
    print(Nx,Ny,"n(+1)=",np.sum(abs(ev-1)<1e-8),"pred",N+Nx+Ny,"n(-1)=",np.sum(abs(ev+1)<1e-8),"pred",N-Nx-Ny+2,
          "n(+-i)=",np.sum(abs(ev-1j)<1e-8),np.sum(abs(ev+1j)<1e-8))
