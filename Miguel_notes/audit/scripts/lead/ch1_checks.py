import numpy as np, itertools
np.set_printoptions(precision=4, suppress=True)
dl=[(1,0),(-1,0),(0,1),(0,-1)]; opp=[1,0,3,2]; sx=[1,0,2,3]; sy=[0,1,3,2]
def idx(x,y,d,Nx,Ny): return ((x-1)*Ny+(y-1))*4+d
def ops(Nx,Ny):
    D=4*Nx*Ny; S=np.zeros((D,D)); Px=np.zeros((D,D)); Py=np.zeros((D,D)); J=np.zeros((D,D)); P0=np.zeros((D,D))
    for x in range(1,Nx+1):
        for y in range(1,Ny+1):
            for d in range(4):
                i=idx(x,y,d,Nx,Ny); nx,ny=x+dl[d][0],y+dl[d][1]
                if 1<=nx<=Nx and 1<=ny<=Ny: S[idx(nx,ny,d,Nx,Ny),i]=1
                else: S[idx(x,y,opp[d],Nx,Ny),i]=1
                Px[idx(Nx+1-x,y,sx[d],Nx,Ny),i]=1; Py[idx(x,Ny+1-y,sy[d],Nx,Ny),i]=1
                J[idx(x,y,opp[d],Nx,Ny),i]=1; P0[idx(Nx+1-x,Ny+1-y,d,Nx,Ny),i]=1
    return S,Px,Py,J,P0
def f(m,L): j=np.arange(1,L+1); return np.sqrt((2-(m==0))/L)*np.cos(np.pi*m/L*(j-.5))
def g(m,L): j=np.arange(1,L+1); return np.sqrt((2-(m==L))/L)*np.sin(np.pi*m/L*(j-.5))
G=0.5*(np.ones((4,4))-2*np.eye(4))
Q=np.array([[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1]])/np.sqrt(2)
rng=np.random.default_rng(1)
for Nx,Ny in [(4,3),(5,5),(6,4),(7,5)]:
    S,Px,Py,J,P0=ops(Nx,Ny); D=S.shape[0]; I=np.eye(D)
    R=Px@Py
    print(Nx,Ny,'JSJ=S^-1',np.allclose(J@S@J,S.T),'[S,Px]',np.allclose(S@Px,Px@S),np.allclose(S@Py,Py@S),'TrR',np.trace(R),'P0SP0',np.allclose(P0@S@P0,S.T), 'R=P0J',np.allclose(R,P0@J))
    L=np.lcm(Nx,Ny); print('  S^(2lcm)=I',np.allclose(np.linalg.matrix_power(S,2*L),I),'smaller period?',[p for p in range(1,2*L) if np.allclose(np.linalg.matrix_power(S,p),I)][:1])
    # random symmetric unitary coin: C = O diag O^T style: C = V V^T with V CUE
    Z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); V,_=np.linalg.qr(Z); C=V@V.T
    CC=np.kron(np.eye(Nx*Ny),C); U=S@CC
    # A = C^dag P0 K : A U A^-1 = C^dag P0 conj(U) P0 C
    AUAi=CC.conj().T@P0@U.conj()@P0@CC
    print('  TR: AUA^-1=U^-1',np.allclose(AUAi,U.conj().T),' A^2=', np.allclose(CC.conj().T@P0@(CC.conj().T).conj()@P0,I))
    # standing wave sectors
    basis=[]
    def vec(ex,ey,c):
        cv=Q[:,c]; return np.kron(np.kron(ex,ey),cv)
    for m in range(Nx):
        for n in range(Ny):
            vs=[vec(f(m,Nx),f(n,Ny),0),vec(f(m,Nx),f(n,Ny),1)]
            if m>0: vs.append(vec(g(m,Nx),f(n,Ny),2))
            if n>0: vs.append(vec(f(m,Nx),g(n,Ny),3))
            basis.append(np.array(vs).T)
    for n in range(Ny): basis.append(vec(g(Nx,Nx),f(n,Ny),2)[:,None])
    for m in range(Nx): basis.append(vec(f(m,Nx),g(Ny,Ny),3)[:,None])
    B=np.hstack(basis); print('  SW basis orthonormal complete',B.shape, np.allclose(B.T@B,np.eye(D)))
    Ps=[b@b.T for b in basis]
    print('  [S,P_a]=0 all', all(np.allclose(S@P,P@S) for P in Ps))
    # leakage formula with random unitary coin
    Ct=Q.conj().T@V@Q
    Lnum=sum(np.linalg.norm((S@np.kron(np.eye(Nx*Ny),V))@P-P@(S@np.kron(np.eye(Nx*Ny),V)))**2 for P in Ps)/(2*D)
    forb=np.ones((4,4),bool); forb[:2,:2]=False; forb[2,2]=False; forb[3,3]=False
    print('  leakage num',Lnum,'formula',0.25*np.sum(np.abs(Ct[forb])**2))
    # gauge
    a,b=0.7,-1.3
    Dg=np.diag(np.exp(1j*np.array([-a/2,a/2,-b/2,b/2])))
    W=np.zeros((D,D),complex)
    for x in range(1,Nx+1):
        for y in range(1,Ny+1):
            for d in range(4):
                i=idx(x,y,d,Nx,Ny); W[i,i]=np.exp(1j*(a*x+b*y))*Dg[d,d]
    Ug=S@np.kron(np.eye(Nx*Ny),V); Db=Dg.conj()
    print('  gauge',np.allclose(W@Ug@W.conj().T, S@np.kron(np.eye(Nx*Ny),Db@V@Db)))
    # Grover spectrum check: sector blocks
    UG=S@np.kron(np.eye(Nx*Ny),G)
    ev=np.sort(np.angle(np.linalg.eigvals(UG)))
    blk=[]
    for b_ in basis: blk+=list(np.angle(np.linalg.eigvals(b_.T@UG@b_)))
    print('  Grover block-diag exact', np.allclose(np.sort(blk),ev,atol=1e-8), 'offblock norm', max(np.linalg.norm(UG@b_-b_@(b_.T@UG@b_)) for b_ in basis))
print('Gtilde',Q.T@G@Q)
