import numpy as np
from qw import *
np.set_printoptions(precision=6, suppress=True)
K = np.array([[1.154349, -0.635057, 0.212309, -0.148986],
              [-0.635057, 0.875129, 0.203120, -1.258544],
              [0.212309, 0.203120, 1.490150, 1.547436],
              [-0.148986, -1.258544, 1.547436, -0.761511]])
Nx, Ny = 10, 6
Sff = shift(Nx, Ny, 'ff')
print('S_ff symmetric', np.allclose(Sff, Sff.T), 'involution', np.allclose(Sff @ Sff, np.eye(240)), 'trace', np.trace(Sff))


def Klam(l):
    M = K.copy()
    M[:2, 2:] *= l
    M[2:, :2] *= l
    return M


def phases(l):
    U = Sff @ np.kron(np.eye(60), expmH(Klam(l)))
    return np.sort(np.angle(np.linalg.eigvals(U)))


def rstats(ph, circular=True, tol=1e-9):
    if circular:
        g = np.diff(np.concatenate([ph, [ph[0] + 2 * np.pi]]))
        pairs = [(g[i], g[(i + 1) % len(g)]) for i in range(len(g))]
    else:
        g = np.diff(ph)
        pairs = [(g[i], g[i + 1]) for i in range(len(g) - 1)]
    und = sum(1 for a, b in pairs if a < tol and b < tol)
    zer = sum(1 for a, b in pairs if (a < tol) != (b < tol))
    vals = [min(a, b) / max(a, b) for a, b in pairs if max(a, b) > tol]
    return g, und, zer, np.mean(vals)


ph0 = phases(0.0)
g, und, zer, mean = rstats(ph0)
uniq = []
for p in ph0:
    if not uniq or abs(p - uniq[-1][0]) > 1e-9:
        uniq.append([p, 1])
    else:
        uniq[-1][1] += 1
from collections import Counter
print('lambda=0: distinct phases', len(uniq), ' multiplicity histogram', Counter(m for _, m in uniq))
print('  zero gaps (circular)', int(np.sum(g < 1e-9)), ' undefined 0/0 ratios', und, ' zero ratios', zer, ' mean omitting undefined', mean)
# time reversal A = S_ff K
C = expmH(Klam(0.4))
U = Sff @ np.kron(np.eye(60), C)
print('coin symmetric', np.allclose(C, C.T), ' A U A^-1 = U^-1:', np.abs(Sff @ U.conj() @ Sff - U.conj().T).max())
for l in [0.02, 0.1, 0.2, 0.4, 1.0]:
    ph = phases(l)
    print(f'lambda={l}: <r> circular={rstats(ph)[3]:.6f} linear={rstats(ph, False)[3]:.6f}')

print('\n== overlap <f_p, g_m> exact vs (4/pi) m/(m^2-p^2) ==')
for L in [20, 200]:
    for (p, m) in [(1, 2), (2, 5), (0, 3), (4, 7), (10, 13)]:
        ex = fprof(L, p) @ gprof(L, m)
        ap = 4 / np.pi * m / (m * m - p * p)
        print(f'L={L} p={p} m={m}: exact={ex:.5f} approx={ap:.5f}')
    print('  parity rule: max |<f_p,g_m>| for p+m even:', max(abs(fprof(L, p) @ gprof(L, m)) for p in range(L) for m in range(1, L + 1) if (p + m) % 2 == 0))
