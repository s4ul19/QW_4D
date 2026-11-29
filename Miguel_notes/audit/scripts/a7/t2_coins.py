import numpy as np
from qw import *
np.set_printoptions(precision=4, suppress=True)
q1, q2, q3 = [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]

print("== table 'Where each coin sits' ==")
coins = {'I': np.eye(4), 'P': P, 'G': G, 'F_c': Fc, 'F_p': Fp, 'B_I': BI, 'B_II': BII,
         'C_G(pi/4)': CG(np.pi / 4), 'C_G(pi/3)': CG(np.pi / 3),
         'B_II(pi/4)': BIIt(np.pi / 4), 'B_II(pi/2)': BIIt(np.pi / 2)}
for n, C in coins.items():
    assert np.allclose(C @ C.conj().T, np.eye(4))
    ls, (mn, ab) = Lsw(C), Lstar_grid(C, 181)
    print(f"{n:11s} Lsw={ls:.4f} L*grid={mn:.4f} split={split(C):.4f} Mq=({Mq(C,q1):.3f},{Mq(C,q2):.3f},{Mq(C,q3):.3f})"
          f" [C,J]={np.linalg.norm(C@J-J@C):.2e} sym={np.allclose(C,C.T)}")

print("\n== B_II(theta) gauge minimum range ==")
vals = []
for th in np.linspace(0, np.pi, 21):
    vals.append(Lstar_grid(BIIt(th), 121)[0])
print(np.round(vals, 4), 'min', min(vals))

print("\n== C' = D_phi G D_phi ==")
Dphi = np.diag([np.exp(1j * np.pi / 4), np.exp(-1j * np.pi / 4), 1, 1])
Cp = Dphi @ G @ Dphi
print('Lsw(C\')=', Lsw(Cp), ' 1/2 sin^2(pi/3)=', .5 * np.sin(np.pi / 3) ** 2)
for (Nx, Ny) in [(5, 4), (6, 6)]:
    W = np.diag([np.exp(1j * np.pi * x / 2) * Dphi.conj()[d, d] for x in range(1, Nx + 1)
                 for y in range(1, Ny + 1) for d in range(4)])
    print(Nx, Ny, 'W U_G W^+ - U_C\' :', np.abs(W @ walk(G, Nx, Ny) @ W.conj().T - walk(Cp, Nx, Ny)).max())

print("\n== exact gauge minimum of modified Grover: F formula ==")
rng = np.random.default_rng(0)
mx = 0
for _ in range(2000):
    th, a, b = rng.uniform(0, np.pi, 3)
    t, u, v = np.cos(th) ** 2, np.sin(a) ** 2, np.sin(b) ** 2
    F = 2 + 2 * t - 2 * (1 + t) * (u + v) + 2 * t * (u * u + v * v) + (4 - 2 * t) * u * v
    Fnum = 4 * (1 - Lsw(Dg(a, b) @ CG(th) @ Dg(a, b)))
    mx = max(mx, abs(F - Fnum))
print('max |F_formula - F_numeric| =', mx)
for th in [0.3, np.pi / 3, 1.2, 2.5]:
    print(f"theta={th:.3f}: L*grid={Lstar_grid(CG(th),181)[0]:.6f}  1/2 sin^2={.5*np.sin(th)**2:.6f}")

print("\n== Hadamard per axis ==")
H = np.array([[1, 1], [1, -1]]) / s2
HH = np.kron(np.eye(2), H)
print('Lsw(H+H)=', Lsw(HH), ' coherent of D H D at a=b=pi/4:')
print(np.round(coh(Dg(np.pi / 4, np.pi / 4) @ HH @ Dg(np.pi / 4, np.pi / 4)), 4))

print("\n== compass Fourier ==")
D = np.diag([1j, -1j, 1, 1])
print('Lsw(Fc)=', Lsw(Fc))
print(np.round(coh(D @ Fc @ D), 4))
for (Nx, Ny) in [(5, 3), (4, 4)]:
    W = np.diag([(-1) ** x * np.diag([-1j, 1j, 1, 1])[d, d] for x in range(1, Nx + 1)
                 for y in range(1, Ny + 1) for d in range(4)])
    print(Nx, Ny, 'W U_F W^+ - U_{DFcD}:', np.abs(W @ walk(Fc, Nx, Ny) @ W.conj().T - walk(D @ Fc @ D, Nx, Ny)).max())

print("\n== permutation P: exact L* ==")
gs = np.linspace(0, np.pi, 50)
print('min over gauge of Lsw(DPD)=', min(Lsw(Dg(a, b) @ P @ Dg(a, b)) for a in gs for b in gs))

print("\n== real-generator variant ==")
for th in [np.pi / 3, 0.7]:
    c, s = np.cos(th), np.sin(th)
    Ct = np.zeros((4, 4))
    Ct[:2, :2] = [[0, 1], [1, 0]]
    Ct[2:, 2:] = [[-c, s], [-s, -c]]
    Cr = Q @ Ct @ Q.T
    print('unitary', np.allclose(Cr @ Cr.T, np.eye(4)), 'sym', np.allclose(Cr, Cr.T), 'Lsw', Lsw(Cr), .5 * s * s,
          '[C,J]', np.linalg.norm(Cr @ J - J @ Cr), 'sy C sy = C^T', np.allclose(sigy @ Cr @ sigy, Cr.T),
          'sx C sx=C^T', np.allclose(sigx @ Cr @ sigx, Cr.T), 'JCJ=C^T', np.allclose(J @ Cr @ J, Cr.T))

print("\n== C_rot(phi) ==")
eta = np.pi / 4
Re = np.array([[np.cos(eta), -np.sin(eta)], [np.sin(eta), np.cos(eta)]])
B = np.kron(np.eye(2), Re)
for ph in [0.0, 0.3, 0.6, 1.0, 1.25]:
    C = B @ expmH(P, ph)
    Lrc = (abs(C[:2, 2:]) ** 2).sum() / 4 + (abs(C[2:, :2]) ** 2).sum() / 4
    print(f"phi={ph}: Lrc={Lrc:.4f} sin^2={np.sin(ph)**2:.4f} Mq=({Mq(C,q1):.4f},{Mq(C,q2):.4f},{Mq(C,q3):.4f}) "
          f"2min={2*min(np.cos(ph)**2,np.sin(ph)**2):.4f} JCJ=C^T {np.allclose(J@C@J,C.T)} "
          f"GamCbarGam=C {np.allclose(Gam@C.conj()@Gam,C)} [C,J]={np.linalg.norm(C@J-J@C):.3f} Lsw={Lsw(C):.4f}")
print('L*(B_eta)=', Lstar_grid(B, 181)[0])

print("\n== modified Grover: diagonal reflection on square ==")
for th in [np.pi / 3, np.pi / 2, 0.7]:
    C = CG(th)
    print(th, '[C,tau]', np.linalg.norm(C @ tau - tau @ C), '[C,J]', np.linalg.norm(C @ J - J @ C),
          '[C,sigx]', np.linalg.norm(C @ sigx - sigx @ C), '[C,Jtau]', np.linalg.norm(C @ J @ tau - J @ tau @ C))
