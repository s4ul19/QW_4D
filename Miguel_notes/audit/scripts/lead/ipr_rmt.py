import numpy as np
exec(open('ch1_checks.py').read().split("G=0.5")[0])
def CG(t):
    c,s=np.cos(t),np.sin(t)
    return 0.5*np.array([[-c,c,1+1j*s,1-1j*s],[c,-c,1-1j*s,1+1j*s],[1+1j*s,1-1j*s,-c,c],[1-1j*s,1+1j*s,c,-c]])
Nx,Ny=19,13; N=Nx*Ny; S,Px,Py,J,P0=ops(Nx,Ny); D=4*N
C=np.kron(np.eye(N),CG(np.pi/4))
Gam=C.conj().T@P0
print('Gamma symmetric',np.allclose(Gam,Gam.T),'Gam Gambar=1',np.allclose(Gam@Gam.conj(),np.eye(D)))
# W symmetric with W^2=Gam: Gam = Re + i Im, commuting real symmetric -> joint eig via random combo
A=Gam.real; B=Gam.imag
w,O=np.linalg.eigh(A+0.37*B)
th=np.angle(np.diag(O.T@Gam@O))
print('diag ok',np.allclose(O.T@Gam@O,np.diag(np.exp(1j*th)),atol=1e-8))
W=O@np.diag(np.exp(1j*th/2))
print('W W^T = Gam',np.allclose(W@W.T,Gam))
rng=np.random.default_rng(0)
phi0=rng.normal(size=(D,400)); phi0/=np.linalg.norm(phi0,axis=0)
for name,phi in [('real basis (A=K)',phi0),('A=C^dag P0 K',W@phi0)]:
    P=(np.abs(phi)**2).reshape(N,4,-1).sum(1); print(name,'mean N*IPR',(N*(P**2).sum(0)).mean())
# check A phi = phi for W phi0
ph=W@phi0[:,0]; print('A-invariant',np.allclose(Gam@ph.conj(),ph))
