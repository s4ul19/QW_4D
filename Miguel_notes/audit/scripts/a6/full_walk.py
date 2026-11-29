import numpy as np
from walk import *
np.set_printoptions(precision=5, suppress=True, linewidth=150)

def eigph(U):
    return np.angle(np.linalg.eigvals(U))

def match_spectra(a, b):
    """max distance between two multisets of unit-circle phases"""
    za = np.sort_complex(np.round(np.exp(1j * a), 9)); zb = np.exp(1j * b)
    # greedy matching
    zb = list(zb); err = 0
    for z in np.exp(1j * a):
        k = np.argmin(np.abs(np.array(zb) - z)); err = max(err, abs(zb[k] - z)); zb.pop(k)
    return err

def general_block_spectrum(Cp, ea, eb, Nx, Ny):
    out = []
    for m in range(Nx):
        for n in range(Ny):
            cx, sxx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
            cy, syy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
            Smn = np.array([[cx, 0, -sxx, 0], [0, cy, 0, -syy], [sxx, 0, cx, 0], [0, syy, 0, cy]])
            Ct = np.zeros((4, 4), complex); Ct[:2, :2] = Cp; Ct[2, 2] = ea; Ct[3, 3] = eb
            keep = [0, 1] + ([2] if m > 0 else []) + ([3] if n > 0 else [])
            B = (Smn @ Ct)[np.ix_(keep, keep)]
            out += list(np.angle(np.linalg.eigvals(B)))
    out += [np.angle(-ea)] * Ny + [np.angle(-eb)] * Nx
    return np.array(out)

print("===== Compass Fourier gauge")
for Nx, Ny in [(7, 5), (8, 6), (6, 6), (5, 8)]:
    S = shift(Nx, Ny); UF = walk(Fc, Nx, Ny, S)
    W = diagop(Nx, Ny, lambda x, y, d: (-1) ** x * [-1j, 1j, 1, 1][d])
    D = np.diag([1j, -1j, 1, 1])
    lhs = W @ UF @ W.conj().T; rhs = walk(D @ Fc @ D, Nx, Ny, S)
    bs = general_block_spectrum(1j * np.array([[0, 1], [1, 0]]), -1, 1j, Nx, Ny)
    ev = eigph(UF)
    Px, Py, Rr, Jc = geom_ops(Nx, Ny)
    Gh = np.kron(np.eye(Nx * Ny), Gam)
    UFp = walk(Fp, Nx, Ny, S)
    cm = lambda A, B: nrm(A @ B - B @ A)
    print(f"{Nx}x{Ny}: gauge id err {nrm(lhs-rhs):.2e}; block-vs-direct {match_spectra(bs, ev):.2e};"
          f" [UF,Py]={cm(UF,Py):.1e} [UF,R G]={cm(UF,Rr@Gh):.1e} [UF,R]={cm(UF,Rr):.2f} [UF,Px]={cm(UF,Px):.2f}"
          f" | Fp: [.,R]={cm(UFp,Rr):.2f} [.,RG]={cm(UFp,Rr@Gh):.2f} [.,Px]={cm(UFp,Px):.2f} [.,Py]={cm(UFp,Py):.2f}")
    # counts of eigenvalue +1 and -i
    print("   n(+1)=", np.sum(np.abs(np.exp(1j*ev)-1)<1e-8), " n(-i)=", np.sum(np.abs(np.exp(1j*ev)+1j)<1e-8),
          " n(+i)=", np.sum(np.abs(np.exp(1j*ev)-1j)<1e-8), " Ny,Nx=", Ny, Nx)

print("===== Grover blocks / counts")
for Nx, Ny in [(7, 5), (8, 6), (6, 6), (4, 9), (12, 8)]:
    S = shift(Nx, Ny); UG = walk(G, Nx, Ny, S); ev = np.exp(1j * eigph(UG))
    np1 = np.sum(abs(ev - 1) < 1e-8); nm1 = np.sum(abs(ev + 1) < 1e-8)
    N = Nx * Ny
    bs = general_block_spectrum(np.array([[0, 1], [1, 0]]), -1, -1, Nx, Ny)
    # analytic dispersive
    ana = []
    for m in range(Nx):
        for n in range(Ny):
            if (m, n) != (0, 0):
                ph = np.arccos(-0.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny)))
                ana += [ph, -ph]
    ana += [0] * (N + Nx + Ny) + [np.pi] * (N - Nx - Ny + 2)
    print(f"{Nx}x{Ny}: n(+1)={np1} (N+Nx+Ny={N+Nx+Ny}) n(-1)={nm1} (N-Nx-Ny+2={N-Nx-Ny+2}); block err {match_spectra(bs, eigph(UG)):.1e}; analytic err {match_spectra(np.array(ana), eigph(UG)):.1e}")
# char poly check
for m, n, Nx, Ny in [(2, 3, 7, 5), (1, 1, 4, 9), (0, 2, 7, 5), (3, 0, 7, 5)]:
    cx, sxx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx); cy, syy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
    Um = np.array([[0, cx, sxx, 0], [cy, 0, 0, syy], [0, sxx, -cx, 0], [syy, 0, 0, -cy]])
    keep = [0, 1] + ([2] if m > 0 else []) + ([3] if n > 0 else [])
    B = Um[np.ix_(keep, keep)]
    cp = np.poly(B)
    target = np.polymul([1, 0, -1] if len(keep) == 4 else [1, -1], [1, cx + cy, 1])
    print(f"  charpoly (m,n)=({m},{n}) dim {len(keep)}: {np.round(cp,10)} vs {np.round(target,10)}")
    # also compare with general formula S_mn (sigma_x + -1 + -1)
    Smn = np.array([[cx, 0, -sxx, 0], [0, cy, 0, -syy], [sxx, 0, cx, 0], [0, syy, 0, cy]])
    Gt = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
    print("    U_mn == S_mn Gt:", np.allclose(Um, Smn @ Gt))

print("===== Grover 40x35 sector counting (analytic)")
Nx, Ny = 40, 35
for px in (1, -1):
    for py in (1, -1):
        rank = f1 = fm1 = pairs = 0
        for m in range(Nx):
            for n in range(Ny):
                if (-1) ** m == px and (-1) ** n == py:
                    r = 2 + (m > 0) + (n > 0); rank += r
                    if (m, n) == (0, 0):
                        f1 += 1; fm1 += 1
                    else:
                        pairs += 1; f1 += (r >= 3); fm1 += (r == 4)
        for n in range(Ny):  # H terminal: px = (-1)^Nx, py=(-1)^n
            if (-1) ** Nx == px and (-1) ** n == py:
                rank += 1; f1 += 1
        for m in range(Nx):  # V terminal: px=(-1)^m, py=(-1)^Ny
            if (-1) ** m == px and (-1) ** Ny == py:
                rank += 1; f1 += 1
        print(f"  ({px:+d},{py:+d}) rank {rank} flat+1 {f1} flat-1 {fm1} pairs {pairs}")
