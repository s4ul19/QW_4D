import numpy as np, time
from qw import *
C = CG(np.pi/3)
for (Nx,Ny) in [(25,19),(40,13),(29,18),(26,18)]:
    t=time.time()
    ev = np.linalg.eigvals(walk(C,Nx,Ny))
    print(Nx,Ny,'n(+1)=',int(np.sum(abs(ev-1)<1e-7)),'n(-1)=',int(np.sum(abs(ev+1)<1e-7)), f'{time.time()-t:.1f}s', flush=True)
