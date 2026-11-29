import numpy as np
from math import gcd
from collections import defaultdict

TOL = 1e-11

def modes(Nx, Ny):
    out = []
    for m in range(Nx):
        for n in range(Ny):
            if (m, n) == (0, 0):
                continue
            s = np.cos(np.pi*m/Nx) + np.cos(np.pi*n/Ny)
            phi = np.arccos(-s/2)
            out.append((phi, m, n))
    return out

def groups(Nx, Ny):
    md = sorted(modes(Nx, Ny))
    gr = []; cur = [md[0]]
    for t in md[1:]:
        if t[0] - cur[-1][0] < TOL:
            cur.append(t)
        else:
            gr.append(cur); cur = [t]
    gr.append(cur)
    return [g for g in gr if len(g) > 1]

def kind(group, Nx, Ny):
    g = gcd(Nx, Ny); px, py = Nx//g, Ny//g
    ms = [(m, n) for _, m, n in group]
    def onlat(m, n):
        return m % px == 0 and n % py == 0
    if abs(group[0][0] - np.pi/2) < 1e-9:
        return 'vanHove'
    if len(ms) == 2 and all(onlat(*mn) for mn in ms):
        (m1, n1), (m2, n2) = ms
        if (m1//px, n1//py) == (n2//py * 1, m2//px) or (m1//px == n2//py and n1//py == m2//px):
            return 'swap-edge' if 0 in (m1, n1) else 'swap-int'
    return 'OTHER'

def zero_gaps(Nx, Ny, halfcircle=False):
    """zero gaps inside D2 parity sectors among dispersive levels on full circle"""
    sec = defaultdict(list)
    for phi, m, n in modes(Nx, Ny):
        key = ((-1)**m, (-1)**n)
        sec[key].append(phi)
        if not halfcircle:
            sec[key].append(-phi)
    zg = 0
    for k, L in sec.items():
        L = np.sort(L)
        zg += int(np.sum(np.diff(L) < TOL))
    return zg

if __name__ == '__main__':
    for Nx, Ny in [(19, 13), (17, 13), (23, 17), (31, 23), (9, 7), (20, 15), (40, 35), (8, 6), (10, 10), (21, 14), (3, 2), (15, 10), (20, 13), (16, 9)]:
        gs = groups(Nx, Ny)
        kinds = defaultdict(int)
        for gp in gs:
            kinds[kind(gp, Nx, Ny)] += 1
        print(f"{Nx}x{Ny} gcd={gcd(Nx,Ny)}: #degenerate groups (phi>0)={len(gs)} kinds={dict(kinds)} "
              f"zero gaps in D2 sectors: full circle={zero_gaps(Nx,Ny)}, (0,pi) only={zero_gaps(Nx,Ny,True)}")
        for gp in gs:
            if kind(gp, Nx, Ny) == 'OTHER' or (Nx, Ny) in [(20, 15), (40, 35)]:
                print('    ', round(gp[0][0]/np.pi, 6), [(m, n, ((-1)**m, (-1)**n)) for _, m, n in gp], kind(gp, Nx, Ny))
    # exhaustive search of coprime rectangles for ANY dispersive degeneracy
    bad = []
    for Nx in range(2, 41):
        for Ny in range(2, Nx+1):
            if gcd(Nx, Ny) == 1:
                gs = groups(Nx, Ny)
                if gs:
                    bad.append((Nx, Ny, [[(m, n) for _, m, n in g] for g in gs][:3]))
    print("coprime rectangles (2<=Ny<=Nx<=40) with a dispersive degeneracy:", len(bad))
    for b in bad[:30]:
        print('   ', b)
