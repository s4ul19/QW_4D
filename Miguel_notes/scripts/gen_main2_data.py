import os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Figures")

def build_shift_and_R(Nx, Ny):
    N = Nx * Ny
    D = 4 * N
    S_idx = np.zeros(D, dtype=int)
    Px_idx = np.zeros(D, dtype=int)
    Py_idx = np.zeros(D, dtype=int)
    R_idx = np.zeros(D, dtype=int)
    deltas = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    opp = [1, 0, 3, 2]
    sx_map = [1, 0, 2, 3]
    sy_map = [0, 1, 3, 2]
    for x in range(Nx):
        for y in range(Ny):
            for d in range(4):
                idx = (x * Ny + y) * 4 + d
                nx, ny = x + deltas[d][0], y + deltas[d][1]
                if 0 <= nx < Nx and 0 <= ny < Ny:
                    S_idx[idx] = (nx * Ny + ny) * 4 + d
                else:
                    S_idx[idx] = (x * Ny + y) * 4 + opp[d]
                Px_idx[idx] = ((Nx - 1 - x) * Ny + y) * 4 + sx_map[d]
                Py_idx[idx] = (x * Ny + (Ny - 1 - y)) * 4 + sy_map[d]
                R_idx[idx] = ((Nx - 1 - x) * Ny + (Ny - 1 - y)) * 4 + opp[d]
    return S_idx, Px_idx, Py_idx, R_idx

def coin_CG(theta):
    c, s = np.cos(theta), np.sin(theta)
    return 0.5 * np.array([
        [-c, c, 1 + 1j * s, 1 - 1j * s],
        [c, -c, 1 - 1j * s, 1 + 1j * s],
        [1 + 1j * s, 1 - 1j * s, -c, c],
        [1 - 1j * s, 1 + 1j * s, c, -c]
    ], dtype=complex)

def full_walk(Nx, Ny, C, S_idx):
    N = Nx * Ny
    D = 4 * N
    U = np.zeros((D, D), dtype=complex)
    for i in range(N):
        rows = S_idx[4 * i : 4 * i + 4]
        U[np.ix_(rows, range(4 * i, 4 * i + 4))] = C
    return U

def compute_ipr(vecs, N):
    # vecs: (4N, M)
    probs = np.sum(np.abs(vecs.reshape(N, 4, -1)) ** 2, axis=1)  # (N, M)
    return np.sum(probs ** 2, axis=0)

# -------------------------------------------------------------------------
# 1. 9x7 standing-wave envelopes and eigenstate densities for (m,n) = (3,2)
# -------------------------------------------------------------------------
def gen_9x7_envelopes():
    Nx, Ny = 9, 7
    m, n = 3, 2
    x = np.arange(1, Nx + 1)
    y = np.arange(1, Ny + 1)
    fx = np.sqrt(2 / Nx) * np.cos(np.pi * m * (x - 0.5) / Nx)
    gx = np.sqrt(2 / Nx) * np.sin(np.pi * m * (x - 0.5) / Nx)
    fy = np.sqrt(2 / Ny) * np.cos(np.pi * n * (y - 0.5) / Ny)
    gy = np.sqrt(2 / Ny) * np.sin(np.pi * n * (y - 0.5) / Ny)

    E_pp = np.outer(fx, fy)
    E_hm = np.outer(gx, fy)
    E_vm = np.outer(fx, gy)

    # Identity running-wave eigenstate (a_mn - i c_mn)/sqrt(2): P_Id(x,y) = 0.5*(fx^2 + gx^2)*fy^2
    P_id = 0.5 * np.outer(fx ** 2 + gx ** 2, fy ** 2)

    # Grover dispersive eigenstate psi_{mn}^+
    cx, sx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
    cy, sy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
    cphi = -0.5 * (cx + cy)
    sphi2 = 1.0 - cphi ** 2
    wab = (1.0 - cx * cy) / (2.0 * sphi2)
    wc = (sx ** 2) / (4.0 * sphi2)
    wd = (sy ** 2) / (4.0 * sphi2)
    P_gr = wab * np.outer(fx ** 2, fy ** 2) + wc * np.outer(gx ** 2, fy ** 2) + wd * np.outer(fx ** 2, gy ** 2)

    for name, mat in [("env_pp", E_pp), ("env_hm", E_hm), ("env_vm", E_vm), ("den_id", N_scale := Nx * Ny * P_id), ("den_gr", Nx * Ny * P_gr)]:
        path = os.path.join(OUT, f"m2_9x7_{name}.dat")
        with open(path, "w") as f:
            f.write("x y z\n")
            for iy in range(Ny):
                for ix in range(Nx):
                    f.write(f"{ix+1} {iy+1} {mat[ix, iy]:.6f}\n")
                f.write("\n")

# -------------------------------------------------------------------------
# 2. Analytical vs Numerical IPR on 19x13 (coprime) and 20x15 (commensurate)
# -------------------------------------------------------------------------
def d2_sectors_basis(Nx, Ny, Px_idx, Py_idx):
    D = 4 * Nx * Ny
    I = np.eye(D)
    Px = I[:, Px_idx]
    Py = I[:, Py_idx]
    bases = {}
    for sx in [+1, -1]:
        for sy in [+1, -1]:
            Proj = 0.25 * (I + sx * Px) @ (I + sy * Py)
            # QR / SVD for orthonormal basis
            u, s, _ = np.linalg.svd(Proj)
            B = u[:, s > 0.5]
            bases[(sx, sy)] = B
    return bases

def gen_ipr_anatomy():
    rng = np.random.default_rng(42)
    for Nx, Ny, tag in [(19, 13, "19x13"), (20, 15, "20x15")]:
        N = Nx * Ny
        S_idx, Px_idx, Py_idx, _ = build_shift_and_R(Nx, Ny)
        U = full_walk(Nx, Ny, coin_CG(0.0), S_idx)
        bases = d2_sectors_basis(Nx, Ny, Px_idx, Py_idx)

        disp_rows = []
        flat_rows = []
        for (sx, sy), B in bases.items():
            Ub = B.conj().T @ U @ B
            # Diagonalize unitary via random Hermitian combination of (Ub+Ub^H)/2 and (Ub-Ub^H)/(2i) or eig
            ev, evec_b = np.linalg.eig(Ub)
            vecs = B @ evec_b
            # Normalize columns
            vecs /= np.linalg.norm(vecs, axis=0, keepdims=True)
            nipr = N * compute_ipr(vecs, N)
            ph = np.angle(ev)
            for k in range(len(ev)):
                if abs(abs(ph[k]) - 0.0) < 1e-7 or abs(abs(ph[k]) - np.pi) < 1e-7:
                    p_norm = 0.0 if abs(ph[k]) < 0.5 else (1.0 if ph[k] > 0 else -1.0)
                    flat_rows.append((p_norm, nipr[k], sx, sy))
                else:
                    # Check if this phase is degenerate within this sector!
                    deg_count = np.sum(np.abs(ph - ph[k]) < 1e-7)
                    # Check if it's a Nyquist mode on 20x15 (m=10 -> cos(phi) = -0.5*cos(pi*n/15))
                    is_nyq = 0
                    if Nx % 2 == 0:
                        for nn in range(Ny):
                            c_nyq = -0.5 * np.cos(np.pi * nn / Ny)
                            if abs(np.cos(ph[k]) - c_nyq) < 1e-8 and abs(nipr[k] - (1.5 - 2 * ((1 - 4*c_nyq**2)/(4*(1-c_nyq**2))) * (1 - (1 - 4*c_nyq**2)/(4*(1-c_nyq**2))))) < 1e-5:
                                is_nyq = 1
                    cat = 2 if deg_count > 1 else (1 if is_nyq else 0)
                    disp_rows.append((ph[k] / np.pi, nipr[k], cat))

        disp_rows.sort(key=lambda r: r[0])
        with open(os.path.join(OUT, f"m2_ipr_{tag}_disp.dat"), "w") as f:
            f.write("phi nipr cat\n")
            for p, ni, c in disp_rows:
                f.write(f"{p:.6f} {ni:.6f} {c}\n")
        with open(os.path.join(OUT, f"m2_ipr_{tag}_flat.dat"), "w") as f:
            f.write("phi nipr\n")
            for p, ni, _, _ in flat_rows:
                f.write(f"{p:.6f} {ni:.6f}\n")

# -------------------------------------------------------------------------
# 3. Sector-resolved staircase, DOS, and full log IPR on 31x23 at theta=0
# -------------------------------------------------------------------------
def gen_31x23_sectors():
    Nx, Ny = 31, 23
    N = Nx * Ny
    S_idx, Px_idx, Py_idx, _ = build_shift_and_R(Nx, Ny)
    U = full_walk(Nx, Ny, coin_CG(0.0), S_idx)
    bases = d2_sectors_basis(Nx, Ny, Px_idx, Py_idx)

    # Full log IPR sample (resolved by D2 sectors)
    ipr_all = []
    stair_dict = {}
    all_pos_phis = []
    for (sx, sy), B in bases.items():
        Ub = B.conj().T @ U @ B
        ev, evec_b = np.linalg.eig(Ub)
        vecs = B @ evec_b
        vecs /= np.linalg.norm(vecs, axis=0, keepdims=True)
        ipr = compute_ipr(vecs, N)
        ph = np.angle(ev)
        label = f"{'+' if sx>0 else '-'}{'+' if sy>0 else '-'}"
        for k in range(len(ev)):
            is_f = 1 if (abs(ph[k]) < 1e-7 or abs(abs(ph[k]) - np.pi) < 1e-7) else 0
            p_clean = (1.0 if ph[k] < -3.1415 else ph[k] / np.pi)
            if abs(abs(ph[k]) - np.pi) < 1e-7:
                p_clean = 1.0 if (k % 2 == 0) else -1.0
            ipr_all.append((p_clean, ipr[k], is_f))
        pos = np.sort(ph[(ph > 1e-7) & (ph < np.pi - 1e-7)]) / np.pi
        stair_dict[label] = pos
        all_pos_phis.extend(pos)

    with open(os.path.join(OUT, "m2_31x23_logipr.dat"), "w") as f:
        f.write("phi ipr is_flat\n")
        for p, v, fl in ipr_all:
            f.write(f"{p:.5f} {v:.6e} {fl}\n")

    # Staircase evaluated on 120 grid points in [0, 1]
    grid = np.linspace(0.0, 1.0, 121)
    with open(os.path.join(OUT, "m2_31x23_stair.dat"), "w") as f:
        f.write("phi pp pm mp mm\n")
        for g in grid:
            vals = [int(np.sum(stair_dict[k] <= g)) for k in ["++", "+-", "-+", "--"]]
            f.write(f"{g:.4f} {vals[0]} {vals[1]} {vals[2]} {vals[3]}\n")

    # DOS histogram on (0, 1) in 32 bins
    bins = np.linspace(0.0, 1.0, 33)
    hist, edges = np.histogram(all_pos_phis, bins=bins, density=True)
    with open(os.path.join(OUT, "m2_31x23_dos.dat"), "w") as f:
        f.write("phi rho\n")
        for i in range(len(hist)):
            f.write(f"{edges[i]:.5f} {hist[i]:.5f}\n")
            f.write(f"{edges[i+1]:.5f} {hist[i]:.5f}\n")

# -------------------------------------------------------------------------
# 4. 6-panel IPR crossover collage on 19x13 (theta = 0, pi/32, pi/16, pi/8, pi/4, pi/3)
# -------------------------------------------------------------------------
def gen_19x13_collage():
    Nx, Ny = 19, 13
    N = Nx * Ny
    D = 4 * N
    S_idx, Px_idx, Py_idx, R_idx = build_shift_and_R(Nx, Ny)

    # Build R=+1 and R=-1 bases
    visited = np.zeros(D, dtype=bool)
    pairs = []
    for idx in range(D):
        if not visited[idx]:
            ridx = R_idx[idx]
            visited[idx] = visited[ridx] = True
            pairs.append((idx, ridx))
    Bp = np.zeros((D, len(pairs)), dtype=complex)
    Bm = np.zeros((D, len(pairs)), dtype=complex)
    for k, (i, j) in enumerate(pairs):
        Bp[i, k] = 1 / np.sqrt(2); Bp[j, k] = 1 / np.sqrt(2)
        Bm[i, k] = 1 / np.sqrt(2); Bm[j, k] = -1 / np.sqrt(2)

    angles = [
        ("0", 0.0),
        ("pi32", np.pi / 32),
        ("pi16", np.pi / 16),
        ("pi8", np.pi / 8),
        ("pi4", np.pi / 4),
        ("pi3", np.pi / 3),
    ]
    summary = []
    for tag, th in angles:
        U = full_walk(Nx, Ny, coin_CG(th), S_idx)
        rows = []
        rs = []
        if th == 0.0:
            bases = list(d2_sectors_basis(Nx, Ny, Px_idx, Py_idx).values())
        else:
            bases = [Bp, Bm]
        for B in bases:
            Ub = B.conj().T @ U @ B
            ev, evec_b = np.linalg.eig(Ub)
            vecs = B @ evec_b
            vecs /= np.linalg.norm(vecs, axis=0, keepdims=True)
            nipr = N * compute_ipr(vecs, N)
            ph = np.angle(ev)
            pos = np.sort(ph[(ph > 1e-7) & (ph < np.pi - 1e-7)])
            g = np.diff(pos); g[g < 1e-9] = 0.0
            for i in range(len(g) - 1):
                if g[i] == 0 and g[i + 1] == 0: continue
                rs.append(min(g[i], g[i + 1]) / max(g[i], g[i + 1]))
            for k in range(len(ev)):
                is_f = 1 if (abs(ph[k]) < 1e-7 or abs(abs(ph[k]) - np.pi) < 1e-7) else 0
                p_val = ph[k] / np.pi
                if abs(abs(ph[k]) - np.pi) < 1e-7:
                    p_val = 1.0 if (k % 2 == 0) else -1.0
                rows.append((p_val, nipr[k], is_f))
        summary.append((tag, np.mean(rs), np.std(rs) / np.sqrt(len(rs)), len(rs)))
        with open(os.path.join(OUT, f"m2_col19x13_{tag}.dat"), "w") as f:
            f.write("phi nipr is_flat\n")
            for p, ni, fl in rows:
                f.write(f"{p:.5f} {ni:.5f} {fl}\n")
    print("Collage summary (19x13):", summary)

# -------------------------------------------------------------------------
# 5. Entanglement entropy (coin-position S_cp & inter-axis S_x) on 19x13 and 20x15
# -------------------------------------------------------------------------
def vn_entropy_bits(rho):
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-15]
    return float(-np.sum(ev * np.log2(ev)))

def compute_entropies(vec, Nx, Ny):
    # vec has shape (4*Nx*Ny,) ordered as (x, y, d)
    psi = vec.reshape(Nx, Ny, 4)
    # Coin reduced density matrix (4x4): trace over (x, y)
    psi_pos_coin = psi.reshape(Nx * Ny, 4)
    rho_coin = psi_pos_coin.conj().T @ psi_pos_coin
    s_cp = vn_entropy_bits(rho_coin)
    # X-axis reduced density matrix (Nx x Nx): trace over (y, d)
    psi_x_rest = psi.reshape(Nx, Ny * 4)
    rho_x = psi_x_rest @ psi_x_rest.conj().T
    s_x = vn_entropy_bits(rho_x)
    # Y-axis reduced density matrix (Ny x Ny): trace over (x, d)
    psi_y_rest = np.transpose(psi, (1, 0, 2)).reshape(Ny, Nx * 4)
    rho_y = psi_y_rest @ psi_y_rest.conj().T
    s_y = vn_entropy_bits(rho_y)
    return s_cp, s_x, s_y

def h2_bin(p):
    if p <= 1e-15 or p >= 1.0 - 1e-15:
        return 0.0
    return float(-p * np.log2(p) - (1.0 - p) * np.log2(1.0 - p))

def gen_entanglement_anatomy():
    max_err_scp = 0.0
    max_err_sx = 0.0
    max_err_sy = 0.0
    for Nx, Ny, tag in [(19, 13, "19x13"), (20, 15, "20x15")]:
        N = Nx * Ny
        S_idx, Px_idx, Py_idx, _ = build_shift_and_R(Nx, Ny)
        U = full_walk(Nx, Ny, coin_CG(0.0), S_idx)
        bases = d2_sectors_basis(Nx, Ny, Px_idx, Py_idx)

        disp_rows = []
        for (sx, sy), B in bases.items():
            Ub = B.conj().T @ U @ B
            ev, evec_b = np.linalg.eig(Ub)
            vecs = B @ evec_b
            vecs /= np.linalg.norm(vecs, axis=0, keepdims=True)
            nipr = N * compute_ipr(vecs, N)
            ph = np.angle(ev)
            for k in range(len(ev)):
                if abs(ph[k]) < 1e-7 or abs(abs(ph[k]) - np.pi) < 1e-7:
                    continue
                scp, sx_ent, sy_ent = compute_entropies(vecs[:, k], Nx, Ny)
                deg_count = np.sum(np.abs(ph - ph[k]) < 1e-7)
                is_nyq = 0
                if Nx % 2 == 0 and deg_count == 1:
                    wc_nyq = 1.0 / (4.0 * np.sin(ph[k]) ** 2)
                    if wc_nyq < 1.0:
                        sx_nyq = h2_bin(wc_nyq)
                        for nn in range(Ny):
                            c_nyq = -0.5 * np.cos(np.pi * nn / Ny)
                            if abs(np.cos(ph[k]) - c_nyq) < 1e-8 and abs(sx_ent - sx_nyq) < 1e-5:
                                is_nyq = 1
                cat = 2 if deg_count > 1 else (1 if is_nyq else 0)
                disp_rows.append((ph[k] / np.pi, scp, sx_ent, sy_ent, nipr[k], cat))

        # Verify exact analytical formulas against all non-degenerate modes on 19x13
        if tag == "19x13":
            analytic_pairs = []
            for m in range(Nx):
                for n in range(Ny):
                    if m == 0 and n == 0:
                        continue
                    cx, cy = np.cos(np.pi * m / Nx), np.cos(np.pi * n / Ny)
                    cphi = -0.5 * (cx + cy)
                    phi = np.arccos(cphi)
                    sphi2 = 1.0 - cphi ** 2
                    wab = (1.0 - cx * cy) / (2.0 * sphi2)
                    wc = (1.0 - cx ** 2) / (4.0 * sphi2)
                    wd = (1.0 - cy ** 2) / (4.0 * sphi2)
                    probs = [p for p in (wab, wc, wd) if p > 1e-15]
                    scp_th = -sum(p * np.log2(p) for p in probs)
                    sx_th = h2_bin(wc)
                    sy_th = h2_bin(wd)
                    analytic_pairs.append((phi / np.pi, scp_th, sx_th, sy_th))
                    analytic_pairs.append((-phi / np.pi, scp_th, sx_th, sy_th))
            analytic_pairs.sort(key=lambda r: r[0])
            disp_rows.sort(key=lambda r: r[0])
            for num_r, th_r in zip(disp_rows, analytic_pairs):
                max_err_scp = max(max_err_scp, abs(num_r[1] - th_r[1]))
                max_err_sx = max(max_err_sx, abs(num_r[2] - th_r[2]))
                max_err_sy = max(max_err_sy, abs(num_r[3] - th_r[3]))

            # Also write exact analytical garland curves for S_x (9 curves) and S_y (6 curves) on 19x13
            for axis_name, L in [("sx", Nx), ("sy", Ny)]:
                gpath = os.path.join(OUT, f"m2_garlands_{axis_name}_{tag}.dat")
                with open(gpath, "w") as gf:
                    gf.write("phi ent branch\n")
                    for m in range(1, L // 2 + 1):
                        cm = abs(np.cos(np.pi * m / L))
                        sm2 = np.sin(np.pi * m / L) ** 2
                        cmax = 0.5 * (1.0 + cm)
                        pmin_pos = np.arccos(cmax) / np.pi
                        pmax_pos = 1.0 - pmin_pos
                        for sign in [-1.0, 1.0]:
                            phis = np.linspace(sign * pmin_pos, sign * pmax_pos, 65)
                            if sign < 0:
                                phis = np.linspace(-pmax_pos, -pmin_pos, 65)
                            for pv in phis:
                                wc_v = min(sm2 / (4.0 * np.sin(np.pi * pv) ** 2), 0.5)
                                gf.write(f"{pv:.6f} {h2_bin(wc_v):.6f} {m}\n")
                            gf.write("\n")

        disp_rows.sort(key=lambda r: r[0])
        with open(os.path.join(OUT, f"m2_ent_{tag}_disp.dat"), "w") as f:
            f.write("phi scp sx sy nipr cat\n")
            for p, scp, sxe, sye, ni, c in disp_rows:
                f.write(f"{p:.6f} {scp:.6f} {sxe:.6f} {sye:.6f} {ni:.6f} {c}\n")
    print(f"Max analytical vs numerical error on 19x13: S_cp={max_err_scp:.3e}, S_x={max_err_sx:.3e}, S_y={max_err_sy:.3e}")

# -------------------------------------------------------------------------
# 6. Notable real-space eigenstate morphologies on 19x13 (flat & dispersive)
# -------------------------------------------------------------------------
def gen_morphology_gallery():
    Nx, Ny = 19, 13
    N = Nx * Ny
    D = 4 * N
    S_idx, _, _, _ = build_shift_and_R(Nx, Ny)
    U = full_walk(Nx, Ny, coin_CG(0.0), S_idx)

    def idx(x1, y1, d):
        return ((x1 - 1) * Ny + (y1 - 1)) * 4 + d

    # Coherent basis vectors in (R, L, U, D) = (0, 1, 2, 3)
    hp = np.array([1, 1, 0, 0], dtype=complex) / np.sqrt(2)
    vp = np.array([0, 0, 1, 1], dtype=complex) / np.sqrt(2)
    hm = np.array([1, -1, 0, 0], dtype=complex) / np.sqrt(2)
    vm = np.array([0, 0, 1, -1], dtype=complex) / np.sqrt(2)

    x_arr = np.arange(1, Nx + 1)
    y_arr = np.arange(1, Ny + 1)
    def f_env(m, L, arr):
        return np.ones_like(arr, dtype=float) / np.sqrt(L) if m == 0 else np.sqrt(2.0 / L) * np.cos(np.pi * m * (arr - 0.5) / L)
    def g_env(m, L, arr):
        return np.zeros_like(arr, dtype=float) if m == 0 else np.sqrt(2.0 / L) * np.sin(np.pi * m * (arr - 0.5) / L)

    def build_mode_state(m, n, kind):
        fx, gx = f_env(m, Nx, x_arr), g_env(m, Nx, x_arr)
        fy, gy = f_env(n, Ny, y_arr), g_env(n, Ny, y_arr)
        a_ket = np.einsum("i,j,k->ijk", fx, fy, hp).reshape(D)
        b_ket = np.einsum("i,j,k->ijk", fx, fy, vp).reshape(D)
        c_ket = np.einsum("i,j,k->ijk", gx, fy, hm).reshape(D)
        d_ket = np.einsum("i,j,k->ijk", fx, gy, vm).reshape(D)
        km, qn = np.pi * m / Nx, np.pi * n / Ny
        cx, sx = np.cos(km), np.sin(km)
        cy, sy = np.cos(qn), np.sin(qn)
        phi = np.arccos(-0.5 * (cx + cy))
        if kind == "disp+":
            v = ((np.exp(1j * phi) + cy) * a_ket - (np.exp(1j * phi) + cx) * b_ket - sx * c_ket + sy * d_ket) / (2.0 * np.sin(phi))
            lam = np.exp(1j * phi)
        elif kind == "flat+":
            v = (np.cos(km / 2) * np.cos(qn / 2) * (a_ket + b_ket) + np.sin(km / 2) * np.cos(qn / 2) * c_ket + np.cos(km / 2) * np.sin(qn / 2) * d_ket) / (np.sqrt(2) * np.sin(phi / 2))
            lam = +1.0 + 0j
        elif kind == "flat-":
            v = (np.sin(km / 2) * np.sin(qn / 2) * (a_ket + b_ket) - np.cos(km / 2) * np.sin(qn / 2) * c_ket - np.sin(km / 2) * np.cos(qn / 2) * d_ket) / (np.sqrt(2) * np.cos(phi / 2))
            lam = -1.0 + 0j
        v /= np.linalg.norm(v)
        err = np.linalg.norm(U @ v - lam * v)
        assert err < 1e-13, f"Eigenstate residual {err} for {(m,n,kind)}"
        return v, np.angle(lam) / np.pi

    # (a) Corner trap at (1,1), lambda = +1: (|1,1,L> + |1,1,D>)? Wait: at (1,1), outward rays hitting walls are L (d=1) and D (d=3)!
    #Wait: let's check G(|L> + |D>) = |R> + |U>, then S at (1,1) moves R->(2,1)? NO!
    # Let's check exact corner trap: G(|R> + |U>) = |L> + |D>, and at (1,1), S(|1,1,L>) = |1,1,R> and S(|1,1,D>) = |1,1,U>!
    v_corner = np.zeros(D, dtype=complex)
    v_corner[idx(1, 1, 0)] = 1.0 / np.sqrt(2)  # R
    v_corner[idx(1, 1, 2)] = 1.0 / np.sqrt(2)  # U
    assert np.linalg.norm(U @ v_corner - v_corner) < 1e-13

    # (b) Bulk 2x2 plaquette cage at {9,10}x{6,7}, lambda = +1:
    # At (9,6): |L>+|D> -> G gives |R>+|U> -> S moves to (10,6,R) and (9,7,U)! Wait: let's check outward rays from plaquette {x0,x0+1}x{y0,y0+1}!
    # At (x0, y0): outward from square is L (1) and D (3) -> G(|L>+|D>) = |R>+|U> -> S sends R to (x0+1,y0,R) and U to (x0,y0+1,U)!
    # Wait: at (x0+1, y0) we need |R>+|D> so G(|R>+|D>)=|L>+|U> -> S sends L to (x0,y0,L) and U to (x0+1,y0+1,U)! YES!!
    x0, y0 = 9, 6
    v_plaq = np.zeros(D, dtype=complex)
    for (xx, yy, d1, d2) in [
        (x0, y0, 1, 3),         # L + D
        (x0 + 1, y0, 0, 3),     # R + D
        (x0, y0 + 1, 1, 2),     # L + U
        (x0 + 1, y0 + 1, 0, 2), # R + U
    ]:
        v_plaq[idx(xx, yy, d1)] = 1.0 / np.sqrt(8)
        v_plaq[idx(xx, yy, d2)] = 1.0 / np.sqrt(8)
    assert np.linalg.norm(U @ v_plaq - v_plaq) < 1e-13

    # (c) Sector-resolved flat-band wave psi_{2,2}^{(+1)}
    v_flatw, ph_c = build_mode_state(2, 2, "flat+")
    # (d) Axial 1D dispersive mode psi_{13,0}^+
    v_axial, ph_d = build_mode_state(13, 0, "disp+")
    # (e) Isotropic diagonal floor mode psi_{6,4}^+ (6/19=0.3158, 4/13=0.3077 -> delta ~ 0)
    v_floor, ph_e = build_mode_state(6, 4, "disp+")
    # (f) Van Hove saddle-point cusp mode psi_{18,1}^+ (m=18, n=1 -> phi/pi ~ 0.50, N*IPR ~ 2.19)
    v_cusp, ph_f = build_mode_state(18, 1, "disp+")

    states = [
        ("a", "Corner cage (1,1), lam=+1", v_corner, 0.0),
        ("b", "Plaquette cage {9,10}x{6,7}", v_plaq, 0.0),
        ("c", "Extended flat (2,2), lam=+1", v_flatw, 0.0),
        ("d", "1D axial (13,0)", v_axial, ph_d),
        ("e", "Isotropic floor (6,4)", v_floor, ph_e),
        ("f", "Saddle cusp (18,1)", v_cusp, ph_f),
    ]
    for tag, desc, v, p_pi in states:
        prob = np.sum(np.abs(v.reshape(Nx, Ny, 4)) ** 2, axis=2)  # (Nx, Ny)
        nipr = float(N * np.sum(prob ** 2))
        scp, sx_e, sy_e = compute_entropies(v, Nx, Ny)
        pmax = float(np.max(prob))
        pmin = float(np.min(prob))
        norm_prob = prob / pmax
        print(f"Morph ({tag}) {desc:28s}: phi/pi={p_pi:+.4f}, N*IPR={nipr:7.3f}, S_cp={scp:.4f}, S_x={sx_e:.4f}, S_y={sy_e:.4f}, Pmin/Pmax={pmin/pmax:.4f}")
        with open(os.path.join(OUT, f"m2_morph_{tag}.dat"), "w") as f:
            f.write("x y pnorm nipr_loc\n")
            for iy in range(Ny):
                for ix in range(Nx):
                    f.write(f"{ix+1} {iy+1} {norm_prob[ix, iy]:.6f} {N * prob[ix, iy]:.6f}\n")
                f.write("\n")

    # 16-state grouped morphology atlas on 19x13
    # Group I: Flat-band hierarchy (lambda = +-1)
    v_c_tr = np.zeros(D, dtype=complex)
    v_c_tr[idx(Nx, Ny, 1)] = 1.0 / np.sqrt(2)  # L at (19,13)
    v_c_tr[idx(Nx, Ny, 3)] = 1.0 / np.sqrt(2)  # D at (19,13)
    assert np.linalg.norm(U @ v_c_tr - v_c_tr) < 1e-13

    v_wall = np.zeros(D, dtype=complex)
    v_wall[idx(9, 1, 1)] = 0.5   # L at (9,1)
    v_wall[idx(9, 1, 2)] = 0.5   # U at (9,1)
    v_wall[idx(10, 1, 0)] = 0.5  # R at (10,1)
    v_wall[idx(10, 1, 2)] = 0.5  # U at (10,1)
    assert np.linalg.norm(U @ v_wall - v_wall) < 1e-13

    v_plaq_m = np.zeros(D, dtype=complex)
    px0, py0 = 5, 8
    for (xx, yy, d1, d2, sgn) in [
        (px0, py0, 1, 3, +1.0),
        (px0 + 1, py0, 0, 3, -1.0),
        (px0, py0 + 1, 1, 2, -1.0),
        (px0 + 1, py0 + 1, 0, 2, +1.0),
    ]:
        v_plaq_m[idx(xx, yy, d1)] = sgn / np.sqrt(8)
        v_plaq_m[idx(xx, yy, d2)] = sgn / np.sqrt(8)
    assert np.linalg.norm(U @ v_plaq_m + v_plaq_m) < 1e-13

    v_flat_43, _ = build_mode_state(4, 3, "flat-")

    # Group II: Quasi-1D axial & waveguide states
    v_ax_2_0, ph_2_0 = build_mode_state(6, 0, "disp+")
    v_ax_16_0, ph_16_0 = build_mode_state(16, 0, "disp+")
    v_ax_0_9, ph_0_9 = build_mode_state(0, 9, "disp+")
    v_wg_9_1, ph_9_1 = build_mode_state(9, 1, "disp+")

    # Group III: Isotropic diagonal carpets (delta ~ 0, floor N*IPR = 1.25)
    v_iso_1_1, ph_1_1 = build_mode_state(1, 1, "disp+")
    v_iso_3_2, ph_3_2 = build_mode_state(3, 2, "disp+")
    v_iso_9_6, ph_9_6 = build_mode_state(9, 6, "disp+")
    v_iso_15_10, ph_15_10 = build_mode_state(15, 10, "disp+")

    # Group IV: Anisotropic nodal-canyon & saddle modes (|delta| >> 0)
    v_sad_1_12, ph_1_12 = build_mode_state(1, 12, "disp+")
    v_sad_18_2, ph_18_2 = build_mode_state(18, 2, "disp+")
    v_sad_2_12, ph_2_12 = build_mode_state(2, 12, "disp+")
    v_sad_17_3, ph_17_3 = build_mode_state(17, 3, "disp+")

    atlas = [
        ("01", "Corner (19,13) +1", v_c_tr, 0.0),
        ("02", "Wall {9,10}x{1} +1", v_wall, 0.0),
        ("03", "Plaquette {5,6}x{8,9} -1", v_plaq_m, 1.0),
        ("04", "Flat wave (4,3) -1", v_flat_43, 1.0),
        ("05", "x-axial (6,0)", v_ax_2_0, ph_2_0),
        ("06", "x-axial (16,0)", v_ax_16_0, ph_16_0),
        ("07", "y-axial (0,9)", v_ax_0_9, ph_0_9),
        ("08", "Waveguide (9,1)", v_wg_9_1, ph_9_1),
        ("09", "Isotropic (1,1)", v_iso_1_1, ph_1_1),
        ("10", "Isotropic (3,2)", v_iso_3_2, ph_3_2),
        ("11", "Isotropic (9,6)", v_iso_9_6, ph_9_6),
        ("12", "Isotropic (15,10)", v_iso_15_10, ph_15_10),
        ("13", "Saddle (1,12)", v_sad_1_12, ph_1_12),
        ("14", "Saddle (18,2)", v_sad_18_2, ph_18_2),
        ("15", "Saddle (2,12)", v_sad_2_12, ph_2_12),
        ("16", "Canyon (17,3)", v_sad_17_3, ph_17_3),
    ]
    for code, desc, v, p_pi in atlas:
        prob = np.sum(np.abs(v.reshape(Nx, Ny, 4)) ** 2, axis=2)
        nipr = float(N * np.sum(prob ** 2))
        scp, sx_e, sy_e = compute_entropies(v, Nx, Ny)
        norm_prob = prob / float(np.max(prob))
        print(f"Atlas {code} {desc:25s}: phi/pi={p_pi:.3f}, N*IPR={nipr:6.2f}, S_cp={scp:.3f}, S_x={sx_e:.3f}, S_y={sy_e:.3f}")
        with open(os.path.join(OUT, f"m2_atlas_{code}.dat"), "w") as f:
            f.write("x y pnorm\n")
            for iy in range(Ny):
                for ix in range(Nx):
                    f.write(f"{ix+1} {iy+1} {norm_prob[ix, iy]:.5f}\n")
                f.write("\n")

if __name__ == "__main__":
    gen_9x7_envelopes()
    gen_ipr_anatomy()
    gen_31x23_sectors()
    gen_19x13_collage()
    gen_entanglement_anatomy()
    gen_morphology_gallery()
    print("All main2 data files generated successfully.")
