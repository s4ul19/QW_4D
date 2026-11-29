import numpy as np
def rstats(ph):
    ph = np.sort(ph); g = np.diff(ph); g[g < 1e-9] = 0
    num = np.minimum(g[:-1], g[1:]); den = np.maximum(g[:-1], g[1:])
    ok = den > 0
    return (num[ok] / den[ok]).mean(), int((g == 0).sum()), int((~ok).sum())
for Nx, Ny in [(40, 35), (40, 24), (41, 25)]:
    allr = []
    for px in (1, -1):
        for py in (1, -1):
            ph = [np.arccos(-0.5 * (np.cos(np.pi*m/Nx) + np.cos(np.pi*n/Ny))) for m in range(Nx) for n in range(Ny)
                  if (m, n) != (0, 0) and (-1)**m == px and (-1)**n == py]
            r, z, und = rstats(np.array(ph))
            print(f"{Nx}x{Ny} ({px:+d},{py:+d}): {len(ph)} phases, <r>={r:.4f}, zero gaps {z}, undefined {und}")
