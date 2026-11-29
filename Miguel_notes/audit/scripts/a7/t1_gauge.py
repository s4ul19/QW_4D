import numpy as np
from qw import *
np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(1)


def haar(n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / s2
    q, r = np.linalg.qr(Z)
    return q * (np.diag(r) / abs(np.diag(r)))


def Wdiag(Nx, Ny, wfun):
    w = np.zeros(4 * Nx * Ny, complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                w[idx(x, y, d, Nx, Ny)] = wfun(x, y, d)
    return np.diag(w)


print("== 1. two-phase gauge identity W U_C W^+ = U_{Dbar C Dbar} ==")
for (Nx, Ny) in [(5, 3), (4, 4), (6, 4)]:
    C = haar(4)
    al, be = rng.uniform(0, 2 * np.pi, 2)
    Dab = np.diag([np.exp(-1j * al / 2), np.exp(1j * al / 2), np.exp(-1j * be / 2), np.exp(1j * be / 2)])
    W = Wdiag(Nx, Ny, lambda x, y, d: np.exp(1j * (al * x + be * y)) * Dab[d, d])
    lhs = W @ walk(C, Nx, Ny) @ W.conj().T
    Db = Dab.conj()
    print(Nx, Ny, 'err', np.abs(lhs - walk(Db @ C @ Db, Nx, Ny)).max())
    # third parameter mu (axis phase E) also allowed
    mu = rng.uniform(0, 2 * np.pi)
    E = np.diag([1, 1, np.exp(1j * mu), np.exp(1j * mu)])
    W2 = W @ np.kron(np.eye(Nx * Ny), E)
    lhs2 = W2 @ walk(C, Nx, Ny) @ W2.conj().T
    C2 = E @ Db @ C @ Db @ E.conj().T
    print('   with extra axis phase mu: err', np.abs(lhs2 - walk(C2, Nx, Ny)).max(),
          ' Lsw change', Lsw(C2) - Lsw(Db @ C @ Db))

print("\n== general diagonal gauge: solve linear constraints numerically ==")
# Unknown phases w(r,d) = exp(i th(r,d)). Condition (for nonzero C_de):
#  th(sigma(r,d)) - th(r,e) = kappa_de (indep of r). Solve the homogeneous linear system
#  differences across r -> count dimension of solution space of th (mod const).
def gauge_dim(C, Nx, Ny):
    Dm = 4 * Nx * Ny
    S = shift(Nx, Ny)
    sig = np.argmax(S, axis=0)  # sig[col]=row
    nz = [(d, e) for d in range(4) for e in range(4) if abs(C[d, e]) > 1e-12]
    rows = []
    sites = [(x, y) for x in range(1, Nx + 1) for y in range(1, Ny + 1)]
    for (d, e) in nz:
        ref = sites[0]
        def vec(r):
            v = np.zeros(Dm)
            v[sig[idx(*r, d, Nx, Ny)]] += 1
            v[idx(*r, e, Nx, Ny)] -= 1
            return v
        v0 = vec(ref)
        for r in sites[1:]:
            rows.append(vec(r) - v0)
    A = np.array(rows)
    rank = np.linalg.matrix_rank(A)
    return Dm - rank  # includes global phase
for name, C in [('Grover', G), ('C_G(pi/3)', CG(np.pi / 3)), ('Haar', haar(4)),
                ('H+H (block)', np.kron(np.eye(2), np.array([[1, 1], [1, -1]]) / s2)),
                ('Permutation P', P), ('B_I', BI), ('B_II', BII)]:
    print(f"{name:14s}", [gauge_dim(C, Nx, Ny) for (Nx, Ny) in [(4, 3), (5, 3), (4, 4)]],
          "(dim of solution space of phases, incl. global; 4 = {alpha,beta,mu,global})")
