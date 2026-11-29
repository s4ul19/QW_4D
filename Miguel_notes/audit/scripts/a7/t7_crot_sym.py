import numpy as np, itertools
from qw import *

def posop(Nx, Ny, fpos, Mdir):
    D = 4 * Nx * Ny
    O = np.zeros((D, D), complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            xx, yy = fpos(x, y)
            for d in range(4):
                for e in range(4):
                    if Mdir[e, d] != 0:
                        O[idx(xx, yy, e, Nx, Ny), idx(x, y, d, Nx, Ny)] = Mdir[e, d]
    return O

eta = np.pi / 4
Re = np.array([[np.cos(eta), -np.sin(eta)], [np.sin(eta), np.cos(eta)]])
Nx, Ny = 5, 4
maps = {'id': lambda x, y: (x, y), 'Px': lambda x, y: (Nx + 1 - x, y), 'Py': lambda x, y: (x, Ny + 1 - y),
        'R': lambda x, y: (Nx + 1 - x, Ny + 1 - y)}
# also checkerboard-sign versions
signed = []
for perm in itertools.permutations(range(4)):
    for signs in itertools.product([1, -1, 1j, -1j], repeat=3):
        M = np.zeros((4, 4), complex)
        sg = (1,) + signs
        for d in range(4):
            M[perm[d], d] = sg[d]
        signed.append((perm, sg, M))
for ph in [0.7]:
    C = np.kron(np.eye(2), Re) @ expmH(P, ph)
    U = walk(C, Nx, Ny)
    found = []
    for mname, f in maps.items():
        for chk in [False, True]:
            for perm, sg, M in signed:
                O = posop(Nx, Ny, f, M)
                if chk:
                    O = np.diag([(-1) ** (x + y) for x in range(1, Nx + 1) for y in range(1, Ny + 1) for d in range(4)]) @ O
                if mname == 'id' and not chk and perm == (0, 1, 2, 3) and all(s == 1 for s in sg):
                    continue
                if np.abs(O @ U - U @ O).max() < 1e-10:
                    found.append(('commute', mname, chk, perm, sg))
                if np.abs(O @ U + U @ O).max() < 1e-10:
                    found.append(('anticommute', mname, chk, perm, sg))
    print('C_rot', ph, 'found:', found[:20], len(found))
    ev = np.angle(np.linalg.eigvals(U))
    print(' number of eigenphases at +-1:', np.sum(abs(np.exp(1j*ev)-1)<1e-8), np.sum(abs(np.exp(1j*ev)+1)<1e-8))
