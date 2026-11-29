import numpy as np
exec(open('ch1_checks.py').read().split("G=0.5")[0])
G=0.5*(np.ones((4,4))-2*np.eye(4))
for Nx,Ny in [(4,3),(5,5),(6,4),(9,7),(8,6)]:
    S,*_=ops(Nx,Ny); N=Nx*Ny
    w=np.linalg.eigvals(S@np.kron(np.eye(N),G))
    print(Nx,Ny,'n(+1)',np.sum(np.abs(w-1)<1e-8),'pred',N+Nx+Ny,' n(-1)',np.sum(np.abs(w+1)<1e-8),'pred',N-Nx-Ny+2)
# block checks
rng=np.random.default_rng(0)
for _ in range(3):
    k,q=rng.uniform(0.1,3,2); cx,sx,cy,sy=np.cos(k),np.sin(k),np.cos(q),np.sin(q)
    U=np.array([[0,cx,sx,0],[cy,0,0,sy],[0,sx,-cx,0],[sy,0,0,-cy]])
    lam=0.3+0.7j
    print('charpoly',np.isclose(np.linalg.det(lam*np.eye(4)-U),(lam**2-1)*(lam**2+(cx+cy)*lam+1)))
    phi=np.arccos(-(cx+cy)/2)
    for sgn in [1,-1]:
        e=np.exp(sgn*1j*phi); v=np.array([e+cy,-(e+cx),-sx,sy])/(2*np.sin(phi))
        print('  disp eig',np.allclose(U@v,e*v),'norm',np.linalg.norm(v))
    vp=np.array([np.cos(k/2)*np.cos(q/2),np.cos(k/2)*np.cos(q/2),np.sin(k/2)*np.cos(q/2),np.cos(k/2)*np.sin(q/2)])/(np.sqrt(2)*np.sin(phi/2))
    vm=np.array([np.sin(k/2)*np.sin(q/2),np.sin(k/2)*np.sin(q/2),-np.cos(k/2)*np.sin(q/2),-np.sin(k/2)*np.cos(q/2)])/(np.sqrt(2)*np.cos(phi/2))
    print('  +1',np.allclose(U@vp,vp),np.linalg.norm(vp),' -1',np.allclose(U@vm,-vm),np.linalg.norm(vm))
