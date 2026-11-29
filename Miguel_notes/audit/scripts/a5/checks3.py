import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from walk import *
rng = np.random.default_rng(7)
sx = np.eye(4)[[1,0,2,3]]; sy = np.eye(4)[[0,1,3,2]]
# random coin commuting with sx and sy: average over group {I,sx,sy,sxsy} won't be unitary; build in joint eigenbasis
for t in range(3):
    W = haar(2, rng); Ct = np.zeros((4,4),complex); Ct[:2,:2]=W; Ct[2,2]=np.exp(1j*rng.uniform(0,6)); Ct[3,3]=np.exp(1j*rng.uniform(0,6))
    C = Q@Ct@Q.T
    print("block coin: [C,sx]=0", np.allclose(C@sx,sx@C), "[C,sy]=0", np.allclose(C@sy,sy@C))
# converse: joint eigenspaces of (sx,sy) in coherent basis
print("sx in coherent basis diag:", np.round(np.diag(Q.T@sx@Q),3), " sy:", np.round(np.diag(Q.T@sy@Q),3))
C = haar(4, rng)
print("Lsw(C)=",Lsw(C), " sym-violation 1-1/4 sum_k||Pk C Pk||^2 over joint (sx,sy) eigenspaces:")
Ps = []
for ex in (1,-1):
    for ey in (1,-1):
        P = (np.eye(4)+ex*sx)@(np.eye(4)+ey*sy)/4
        Ps.append(P)
print(1-0.25*sum(np.linalg.norm(P@C@P)**2 for P in Ps))
Z = np.diag([1,-1,1,-1])
ZGZ = Z@G@Z
print("Lsw(ZGZ)=",Lsw(ZGZ)," L*(ZGZ)=",Lstar(ZGZ,91), " DGD(a=b=pi/2) == -ZGZ:", np.allclose(gaugeD(np.pi/2,np.pi/2)@G@gaugeD(np.pi/2,np.pi/2), -ZGZ))
for Nx,Ny in [(5,3),(4,4)]:
    Uw = walk(ZGZ,Nx,Ny); Dm=Uw.shape[0]
    print(Nx,Ny,"ZGZ sine-sine family max leak", max(np.linalg.norm((np.eye(Dm)-b@b.conj().T)@Uw@b) for _,b in sectors_ss(Nx,Ny)))
# rank of parity projectors
