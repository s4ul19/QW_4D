import numpy as np
from walk import *

def Iop(Nx, Ny, axis):
    def tau(L):
        t = np.zeros((L, L))
        for j in range(L - 1): t[j + 1, j] = 1
        return t
    def ends(L):
        e = np.zeros((L, L)); e[0, 0] = e[-1, -1] = 1; return e
    if axis == 'x':
        return (np.kron(np.kron(0.5 * (tau(Nx) + tau(Nx).T), np.eye(Ny)), np.eye(4))
                + np.kron(np.kron(0.5 * ends(Nx), np.eye(Ny)), sig_x)), ends
    return (np.kron(np.kron(np.eye(Nx), 0.5 * (tau(Ny) + tau(Ny).T)), np.eye(4))
            + np.kron(np.kron(np.eye(Nx), 0.5 * ends(Ny)), sig_y)), ends

Nx, Ny = 6, 5; N = Nx * Ny
C = CG(0.7); Cf = np.kron(np.eye(N), C)
U, Sm, *_ = walk(Nx, Ny, C)
Ix, ends = Iop(Nx, Ny, 'x'); Iy, _ = Iop(Nx, Ny, 'y')
rhs_x = np.kron(np.kron(0.5 * ends(Nx), np.eye(Ny)), C @ sig_x * 0 + (sig_x @ C - C @ sig_x))
rhs_y = np.kron(np.kron(np.eye(Nx), 0.5 * ends(Ny)), sig_y @ C - C @ sig_y)
print("[S,Ix]=", np.abs(Sm @ Ix - Ix @ Sm).max(), " [S,Iy]=", np.abs(Sm @ Iy - Iy @ Sm).max())
print("|[Ix,Cf] - 1/2 ends x [sx,C]| =", np.abs(Ix @ Cf - Cf @ Ix - rhs_x).max(),
      "  |[Iy,Cf] - ...| =", np.abs(Iy @ Cf - Cf @ Iy - rhs_y).max())

# plaquette cage at theta: Phi = sum of outward pairs on {x,x+1}x{y,y+1}
Nx, Ny = 9, 7; N = Nx * Ny
x, y = 4, 3
Phi = np.zeros(4 * N, complex)
for (xx, yy, d1, d2) in [(x, y, L_, D_), (x + 1, y, R_, D_), (x, y + 1, L_, U_), (x + 1, y + 1, R_, U_)]:
    Phi[idx(Nx, Ny, xx, yy, d1)] += 1; Phi[idx(Nx, Ny, xx, yy, d2)] += 1
Phi /= np.linalg.norm(Phi)
for th in [0, 0.1, 0.3, 1.0]:
    U = walk(Nx, Ny, CG(th))[0]
    lk = np.linalg.norm(U @ Phi - Phi)
    print(f"theta={th}: ||U Phi - Phi|| = {lk:.4f};  |1-e^(i th)|/sqrt2 = {abs(1-np.exp(1j*th))/np.sqrt(2):.4f}")
