"""Does low IPR <-> high S_cp hold across all dispersive modes? Compare axial modes with neighbours in phi (19x13 analytic+numeric data)."""
import numpy as np
d = np.loadtxt(r"C:\Users\Miguel\Documents\GitHub\QW_4D\Miguel_notes\Figures\m2_ent_19x13_disp.dat", skiprows=1)
phi, scp, sx, sy, nipr = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4]
axial = (sx < 1e-9) | (sy < 1e-9)
print("#axial:", axial.sum())
viol = 0
for i in np.where(axial & (phi > 0))[0]:
    win = (np.abs(phi - phi[i]) < 0.03) & ~axial
    if win.sum() == 0: continue
    lowerI = nipr[i] < nipr[win].min()
    lowerS = scp[i] < scp[win].min()
    if lowerI and lowerS:
        viol += 1
        if viol <= 4:
            print(f"axial phi/pi={phi[i]:.3f}: NIPR={nipr[i]:.3f} (neighbours min {nipr[win].min():.3f}), S_cp={scp[i]:.3f} (neighbours min {scp[win].min():.3f})")
print("axial modes (phi>0) with BOTH lower IPR and lower S_cp than all non-axial neighbours within 0.03*pi:", viol)
# rank correlation over all states
from numpy import argsort
r1 = argsort(argsort(nipr)); r2 = argsort(argsort(scp))
print("Spearman(NIPR,S_cp) all dispersive:", np.corrcoef(r1, r2)[0, 1])
g = ~axial
r1 = argsort(argsort(nipr[g])); r2 = argsort(argsort(scp[g]))
print("Spearman generic only:", np.corrcoef(r1, r2)[0, 1])
