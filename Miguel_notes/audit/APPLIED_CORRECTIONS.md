# Applied Audit Corrections Report (`main.tex` and `main2.tex`)

*Date:* 2026-11-29  
*Source audit:* `Miguel_notes/audit/AUDIT_main_main2.md`

## 1. Preamble macro addition
Neither `main.tex` nor `main2.tex` originally defined `\clnote` or `\cpnote`. Per Hard Rule 3 of the audit brief, one minimal revtex-compatible macro was added to each preamble:
```latex
\newcommand{\clnote}[1]{{\color{red!70!black}\footnotesize[\textbf{CL:} #1]}}
```

---

## 2. Per-item verification and edit log

Line numbers below reflect the post-audit state of `main.tex` and `main2.tex` (prior to inserting the new Chapter 3 on the generalized integrable coin family in `main2.tex`; see §6).

### Tier 1 — §7.I Replace (`I-1` … `I-26`)

| Item ID | File & line(s) changed | Verification (script + value, or algebra) | Status | Notes |
|---|---|---|---|---|
| `I-1` | `main2.tex:1189–1194`, `2928–2935` | Algebra + `a1/checks_out.txt`: $\langle\mathcal I_x,\mathcal I_y\rangle$ has $\dim = N_xN_y+N_x+N_y$; $\{ \mathcal I_x,\mathcal I_y,U_G \}$ has $\dim = D = 4N_xN_y$. | applied | Replaced overview & summary-box wording so $U_G$ is included alongside $\mathcal I_x,\mathcal I_y$. |
| `I-2` | `main.tex:3368–3392`, `3422–3430`; `main2.tex:1221–1236`, `1518–1528` | Direct algebra from Eq. `(psidisp)`: $(e^{\pm i\varphi}+c_y)+(e^{\pm i\varphi}+c_x) = \pm 2i\sin\varphi \implies |\langle f_mf_n;d\vert\psi^\pm_{mn}\rangle|^2 = 1/2$; monopole weight $(c_y-c_x)^2/(8\sin^2\varphi)$. | applied | Replaced swapped monopole/quadrupole claim and removed "monopole pressure alone drives sound" sentences in both files. |
| `I-3` | `main.tex:2909–2914`, `3511–3515`; `main2.tex:1199–1202`, `1558–1580`, `2924` | `a1/cages.py`: e.g. $5\times 7$: $24+20+4=48$ cages, $\mathrm{rank}=47=n(+1)$ (1 checkerboard relation); $\lambda=-1$: $24+1=25=n(-1)$ with extended $\ket u\otimes\ket d$. | applied | Added explicit $\ket{\Phi^\pm_{x,y}}$ formula in `main2.tex`, stated the single checkerboard linear relation, and noted all flat states except $\ket u\otimes\ket d$ are compact. |
| `I-4` | `main2.tex:2356–2361` | `a3/check_flat.py`: $\rho_{\mathrm{coin}}(\Phi^-) = \rho_{\mathrm{coin}}(\Phi^+)$ with eig $[0.5, 0.25, 0.25, 0]$ and $\langle d\vert\rho\vert d\rangle = 0.0$; $\mathrm{rank}(\Id\otimes\ket d\bra d|_{E_{-1}})=1$. | applied | Replaced $\ket d\bra d$ with $\ket s\bra s$ in $\rho_{\mathrm{coin}}(\Phi^-)$ and added the rank-1 statement on $E_{-1}$. |
| `I-5` | `main2.tex:2361–2369` | `a3/check_flat.py`: $19\times 13$ resolved $\psi^{(\pm 1)}_{mn}$ gives $\max\langle d\vert\rho\vert d\rangle = 4.7\times 10^{-16}$ and $\max S_{\mathrm{cp}} = 1.5817 < \log_2 3 \approx 1.5850$. | applied | Replaced $(0,1.50]$ and dark-$\ket s$ claim with exact $(w_s:w_h:w_v)$ ratios and $0 < S_{\mathrm{cp}} < \log_2 3$ in the joint $(\mathcal I_x,\mathcal I_y)$ basis. |
| `I-6` | `main2.tex:1989–1995` | `a2/t4_morph.py`: $\lvert\langle a\vert c\rangle\rvert = 0.08807$, $\lvert\langle b\vert c\rangle\rvert = 0.16868$, $\lvert\langle a\vert b\rangle\rvert = 0.0$. | applied | Replaced "mutually orthogonal" with "linearly independent eigenvectors of the same $\lambda=+1$ eigenspace; (a) $\perp$ (b) only". |
| `I-7` | `main2.tex:2911–2976` | `a2/t1_ipr_families.py`: all 4 families verified to $\le 3.9\times 10^{-15}$; uniform states $N\,\mathrm{IPR}=1.0$ on even sides; overall $N\,\mathrm{IPR}\in[1,9/4)$. | applied | Restricted Eq. `(iprclosedform)` to $m\notin\{0,N_x/2\}, n\notin\{0,N_y/2\}$ and gave full range $[1/N, 9/(4N))$ across all four families in summary boxes. |
| `I-8` | `main2.tex:1591–1605`, `1715–1761`, `1776–1906` | `a2/t1_ipr_families.py`: $(10,0)$ on $20\times 15$ gives $\varphi/\pi=\pm 2/3$, $N\,\mathrm{IPR}=1.0000$; $(N_x/2,N_y/2)$ gives $\pm 1/2$, $N\,\mathrm{IPR}=1.0000$. | applied | Added uniform $N\,\mathrm{IPR}=1$ family on even sides and renamed "Nyquist" to "quarter-wavelength ($k=\pi/2$)" (preserving `\label{eq:iprnyquist}`). |
| `I-9` | `main2.tex:1864–1955` | `a2/t2_degeneracy.py`: $20\times 15$ has 12 zero gaps in $(0,\pi)$ (2 interior swaps); 123 coprime rectangles $\le 40\times 40$ have dispersive degeneracies (including $4\times 3, 6\times 5, 9\times 4$). | applied | Replaced swap-only explanation with rational cosine identities, prime-side $\ge 7$ linear independence over $\mathbb Q$, half-circle gap convention, and joint $(\mathcal I_x,\mathcal I_y,U_G)$ basis statement. |
| `I-10` | `main2.tex:2613–2621`, `2781–2786` | Algebra: on $19\times 13$, each $m\in\{1..9\}$ garland pairs $m$ and $19-m$ across $n=0..12$ ($2N_y=26$ labels, $4N_y=52$ states; $24 + 9\cdot 52 = 492$). | applied | Fixed garland counts in both main text and `fig:interaxis_comparison` caption. |
| `I-11` | `main.tex:683–688` | Algebra from Eq. `(moderotation)`: $S_x\ket{f_m^x;h_+} = \cos k_m\ket{f_m^x;h_+} + \sin k_m\ket{g_m^x;h_-}$. | applied | Stated walls are diagonal in $h_\pm$ while bulk shift rotates $f_m^x h_+ \leftrightarrow g_m^x h_-$, so channel changes at fixed envelope come from the coin. |
| `I-12` | `main.tex:927–933`, `2640`, `2719` | Algebra: $C=J$ is in $\mathscr P_{\sw}$ ($\widetilde J = \diag(1,1,-1,-1)$) with $U_J^2 = \Id$ (more degenerate than $U_\Id=S$); $D\Id D = D^2 = \Id \iff D=\pm\Id$. | applied | Replaced "most degenerate" with "simplest integrable walk" and qualified "own gauge image" to $D=\Id_4$. |
| `I-13` | `main.tex:1183–1192`, `1255–1265`; `main2.tex:881–886`, `1256–1264` | Algebra: $\widetilde\sigma_x=\diag(1,1,-1,1)$, $\widetilde\sigma_y=\diag(1,1,1,-1) \implies$ joint eigenspaces $\spanof\{h_+,v_+\}, \{h_-\}, \{v_-\}$. | applied | Stated "necessary and sufficient", $\iff [C,\sigma_x]=[C,\sigma_y]=0$, fixed lesson box, and noted solvability of the entire mirror-symmetric coin class in both files. |
| `I-14` | `main.tex:1676–1684`, `1739–1745`, `5527–5529` | Algebra: $(S\CC^{\mathsf T})^{\mathsf T} = \CC S^{-1} = S(P_0 S P_0)\CC S^{-1} = (SP_0)U_C(SP_0)^{-1}$. | applied | Fixed `QWProgramming` column attribution ($B_{\mathrm{II}}^{\mathsf T}$) and added the exact transpose isospectrality/IPR lemma. |
| `I-15` | `main.tex:4422–4424` | Algebra + `a4/t8_out.txt`: on $31\times 23$, $(2N+2-2)/2 = 713$ flat states enter $(0,\pi)$ in total, i.e. $\approx 357$ per $\mathcal R$ sector ($\approx 714$ total). | applied | Replaced "roughly 700 per sector" with "$\approx 357$ per sector ($\approx 714$ in total)". |
| `I-16` | `main.tex:4415` | Wording/benchmark check: $0.486$ is measured at $\theta=\pi/32$; COE is $0.531$. | applied | Replaced `to COE (0.486)` with `to 0.486 (COE: 0.531)`. |
| `I-17` | `main.tex:4215–4223` | Algebra: $\mathcal P_x(\Id\otimes V)\mathcal P_x = -(\Id\otimes V)$ kills diagonal matrix elements in nondegenerate $\mathcal P_x$-definite dispersive states. | applied | Replaced incorrect quadratic-shift generality claim with exact parity-vanishing statement. |
| `I-18` | `main.tex:2211–2219` | Python + `a6/full_walk.out` + algebra: $N_x$ vertical singletons + $1$ from $\mathcal K_{00}$ + $(N_y-1)$ from $\mathcal K_{0n}$ ($1\le n<N_y$) $= N_x+N_y$ states at $-i$. | applied | Stated total multiplicity $n(-i)=N_x+N_y$ (matching $12$ on $7\times 5$, $14$ on $8\times 6$). |
| `I-19` | `main.tex:1312–1315`, `1614–1617`, `1671–1674`, `1721–1726`, `2337`, `2719–2731`, `2792`, `2817`, `5523–5526` | `a6/lstar_analytic.py`: $\mathcal L_{\sw}(DPD)=(1+\sin^2(a+b))/2 \ge 1/2$; $B_{\mathrm I}$ retained $\le 3 \implies 1/4$; $B_{\mathrm{II}}$ $(6-\cos^2 a-\sin^2 b)/8 \ge 1/2$; $F_p \approx 0.0732233$. | applied | Updated all occurrences from numerical upper bounds to exact closed forms for $P, B_{\mathrm I}, B_{\mathrm{II}}$, keeping $F_p$ numerical. |
| `I-20` | `main.tex:4819–4823` | Direct Python check ($L=11$): for $p\ge 1$, $\lvert\langle f_p,g_m\rangle\rvert = \frac{1}{L}\lvert\csc\frac{\pi(m+p)}{2L}+\csc\frac{\pi(m-p)}{2L}\rvert$ to $2\times 10^{-16}$; at $p=0$, $(\sqrt{2}/L)\csc\frac{\pi m}{2L}$. | applied | Restricted asymptotic to $p\ge 1$ and gave exact finite-$L$ cosecant formula plus $p=0$ normalization factor. |
| `I-21` | `main2.tex:267–271` | Convention check vs `main.tex:201–203`: $\lambda_j = e^{i\varphi_j}$, $\varepsilon_j = -\varphi_j \pmod{2\pi}$. | applied | Unified eigenphase ($\varphi_j$) and quasi-energy ($\varepsilon_j = -\varphi_j$) sign convention with `main.tex`. |
| `I-22` | `main2.tex:625–631` | `lead/ipr_rmt.py`: $K$-real random vectors give $N\,\mathrm{IPR}=1.5002$, whereas $\CC^\dagger P_0 K$-real vectors give $1.2497$. | applied | Added exact distinction between site-local reverser $\CC^\dagger\mathcal J K$ ($3/2$) and non-local $\CC^\dagger P_0 K$ ($5/4$). |
| `I-23` | `main.tex:3368–3395`, `3558–3563`; `main2.tex:1533–1545`, `2941–2948` | Algebra: $(U_G+U_G^\dagger)/2 = -(\mathcal I_x+\mathcal I_y)/2$ holds on $\HH_{\mathrm{disp}}$ ($\dim 2N-2$); staggering $\chi_t=(-1)^t\psi_t$ gives leapfrog $c^2=1/2$ near $\varphi=\pi$. | applied | Stated restriction to $\HH_{\mathrm{disp}}$, staggering $\chi_t=(-1)^t\psi_t$, and renamed step index $n\to t$. |
| `I-24` | `main.tex:3679–3695`, `4469–4473`; `main2.tex:3155–3165`, `3793–3796` | `a4/t6_out.txt`: $19\times 13$ has $N_y+1=14$ $\mathcal I_y$-sectors with within-sector $\langle r\rangle = 0.817$ (rigid ladder) and $\mathcal P_y$-resolved $\langle r\rangle = 0.392$. | applied | Replaced Liouville counting with the Laurent-degree-$\pm 1$ single-channel 1D cavity proof ($N_y+1$ sectors). |
| `I-25` | `main2.tex:1209–1213`, `2240`, `2333–2338`, `2515` | Algebra + `a3/check_duality.py`: monotone in $\lvert\delta\rvert$ at fixed $\varphi$ for interior modes; axial modes minimize both $S_{\mathrm{cp}}$ and $N\,\mathrm{IPR}$. | applied | Replaced "inverse duality" with monotone anticorrelation at fixed $\varphi$ for interior modes and noted the axial exception. |
| `I-26` | `main.tex:2951–2954`, `3004–3010`, `3375`; `main2.tex:1221–1224`, `1245–1248`, `1330–1333`, `1539`, `3138–3142` | Algebra: $\sigma_{x,y}=\Id_4-2P$ are reflections; $\{h_-,v_-\}$ form the 2D $E$ irrep of $C_{4v}$; $V_0=W_0\mathcal P_x$ checked. | applied | Fixed reflection terminology, $C_{4v}$ $E$ irrep wording, defined $K_{\mathrm{corner}}$ and $V_0$ in `main2.tex`, and renamed step index $\psi_n\to\psi_t$. |

---

### Tier 2 — §7.II Drop (`II-1` … `II-11`)

| Item ID | File & line(s) changed | Verification | Status | Notes |
|---|---|---|---|---|
| `II-1` | `main2.tex:2370–2378`, `2438`, `2460`, `2529–2531` | `a3/check_degenerate.py`: 1.79-bit circles on $20\times 15$ are `eig` basis artifacts in degenerate spaces that also violate $S_x<1$. | applied | Dropped "rank-4 swap jumps" claim; explained open circles as solver basis artifacts resolved by $(\mathcal I_x,\mathcal I_y,U_G)$. |
| `II-2` | `main2.tex:2345–2356`, `2519` | `a3/check_flat.py`: cages are non-orthogonal vectors inside degenerate $E_{\pm 1}$; basis-independent bound on $E_{+1}$ is $S_{\mathrm{cp}}\le\log_2 3$. | applied | Dropped "exact entanglement quantization"; kept per-cage values and stated basis-independent $S_{\mathrm{cp}}\le\log_2 3$ bound on $E_{+1}$. |
| `II-3` | `main.tex:4325–4331`; `main2.tex:3704–3709` | Inspection of TikZ coordinates: `(0.0,0.386) +- (0,0.010)` was the analytical Poisson constant plotted as data. | applied | Removed the $\theta=0$ coordinate from `fig:r_crossover` in both `main.tex` and `main2.tex` and noted omission in captions. |
| `II-4` | `main2.tex:3426–3431` | `a4/t7_out.txt`: on $19\times 13$ at $\theta=\pi/3$, mean $N\,\mathrm{IPR}=1.465$ while 5th percentile is $1.244$ (not raised to $1.50$). | applied | Removed claim that the lower edge is raised from $1.25$ to $1.50$; kept that the mean moves to $\approx 1.50$. |
| `II-5` | `main.tex:111`, `3627–3636`; `main2.tex:113`, `3032–3036` | Algebra: $C_G(\theta)=C_G(\theta)^{\mathsf T}$ is symmetric and preserves $A^2=+\Id$, unlike antisymmetric gyrotropic/Coriolis terms. | applied | Replaced "gyrotropic / Coriolis deflection" with "symmetric rotation $\ket{h_-}\leftrightarrow\ket{v_-}$ by angle $\theta$". |
| `II-6` | `main.tex:4458–4463` | Logic/algebra: spacing plateau does not prove symmetry breaking; breaking is proved directly by $\norm{[U_G(\theta),\mathcal I_{x,y}]}=\tfrac12\sin\theta$. | applied | Dropped "proves both charges broken" and cited the direct commutator norm instead. |
| `II-7` | `main.tex:4025–4032`, `4440–4480`; `main2.tex:3778–3802` | Algebra + `a4/t3_out_41.txt`: $A^2=+\Id$ gives a symmetric-matrix basis ($\beta=1$, excluding CUE); $41\times 29$ gives $\approx 0.52$ ($0.506$ at $0.45\pi$). | applied | Replaced loop-interference / "locks at 0.531" wording with the $A^2=+\Id$ symmetric-basis $\beta=1$ argument and "approaches the COE value". |
| `II-8` | `main.tex:2269–2271` | Inspection: mode-sector relabeling group was undefined and unproved for $B_{\mathrm I}$. | applied | Dropped the unsupported sentence at `main.tex:2233`. |
| `II-9` | `main.tex:1058–1061` | `a7/t1_gauge.py`: $C\to DCD$ is a walk equivalence only for $D=\diag(e^{ia},e^{-ia},e^{ib},e^{-ib})$ (up to axis/global phases). | applied | Restricted $C\to DCD$ wording to the explicit two-phase diagonal gauge family. |
| `II-10` | `main.tex:2870–2880` | Logic: $\mathcal L^*_{\sw}>0$ shows loss of $\mathscr P_{\sw}$ and its diagonal-gauge orbit, not every conceivable integrable structure. | applied | Replaced "explains precisely why the Grover rotation breaks integrability" with "explains why the standing-wave reduction (and its diagonal-gauge orbit) is lost". |
| `II-11` | `main2.tex:110`, `1203`, `1591`, `1864–1918` | `a2/t2_degeneracy.py`: $3\times 2$ ($g=1$) and $21\times 14$ ($g=7$) share ratio $3/2$ but have distinct spectra. | applied | Retitled section/subsection around commensurability and side arithmetic and dropped continuum aspect-ratio remarks. |

---

### Tier 3 — §7.III Add caveat (`III-1` … `III-18`)

| Item ID | File & line(s) changed | Verification | Status | Notes |
|---|---|---|---|---|
| `III-1` | `main2.tex:2295–2338`, `2397–2425`, `2515–2528` | `a3/check_bounds.py`: $S_{\mathrm{cp}}=3/2$ attained iff $\gcd>1$; $S_{\mathrm{cp}}^{\min}$ has vertical-tangent log-cusp at $\pm\pi/2$; no lattice $\pm\pi/2$ state is a product state. | applied | Added attainment conditions, log-cusp wording, and finite-$N$ non-product caveat. |
| `III-2` | `main2.tex:1673–1712` | `a2/t3_sectors_basis.py`: degenerate mixtures on $20\times 15$ reach $N\,\mathrm{IPR}\approx 1.02$; cusp slope $\pm 3$ is per radian. | applied | Added resolved-mode condition for the $5/4$ floor and per-radian units for slope $\pm 3$. |
| `III-3` | `main2.tex:1933–1942`, `2799–2804` | Cyclotomic $\mathbb Q$-independence proof (Appendix F, E20) + `a2/t2_degeneracy.py`. | applied | Stated that $19\times 13$ and $31\times 23$ are degenerate-free because both sides are primes $\ge 7$. |
| `III-4` | `main.tex:3957–3961`; `main2.tex:3134–3138`, `3299–3307` | `lead/cg_flat.py` & `a4/t4_flat.py`: $n(\pm 1)=8$ on $6\times 4$ and $15$ on $20\times 15$ for all $\theta>0$; corners split $(1-e^{\mp i\theta})$. | applied | Added coprime hypothesis for complete cage melting, commensurate surviving $\pm 1$ counts, and $(1-e^{\pm i\theta})$ corner factors. |
| `III-5` | `main2.tex:3128–3136` | Algebra: $A'=\CC^\dagger\mathcal J K$ requires $[C,J]=0$ (true for $C_G(\theta)$); on squares $\tau$ also survives. | applied | Stated both $A'$ and $A=\CC^\dagger P_0 K$ apply and added $N_x\ne N_y$ proviso. |
| `III-6` | `main2.tex:3407–3413` | Appendix G (`C15`, `C8`): lag-1 spacing-ratio correlation inflates $\sigma$ by $\approx 1.3\times$; at $\theta=\pi/2$ on odd$\times$odd rectangles $V_0\mathcal R=-\mathcal R V_0$ mirrors $(0,\pi)$ about $\pi/2$ ($\times\sqrt 2$). | applied | Added correlated-ratio ($\approx 1.3\times$) and $\theta=\pi/2$ quarter-circle ($\approx\sqrt 2\times$) error-bar caveats. |
| `III-7` | `main2.tex:598–603` | Algebra: $(0,\pi)$ window requires a sector-preserving commuting antiunitary ($\mathcal P_x K$ for $G, C_G(\theta)$). | applied | Added explicit per-coin sector-pairing condition for the $(0,\pi)$ window. |
| `III-8` | `main.tex:1946–1954`; `main2.tex:577–583` | Algebra: COE requires a structured local reverser preserving each desymmetrized sector; real walks without one have chaotic reference $\beta=2$. | applied | Added sector-preservation, local structure, and $\beta=2$ real-walk caveat in both files. |
| `III-9` | `main.tex:1050–1058` | Algebra + `a5/checks3_out.txt`: $\mathcal L_{\sw}(C)=1-\tfrac14\sum_k\norm{\Pi_k C\Pi_k}_F^2$ is invariant under $U(2)\oplus U(1)\oplus U(1)$. | applied | Added full $U(2)$ freedom on $\{h_+,v_+\}$ and the basis-free projector formula. |
| `III-10` | `main.tex:742–757`; `main2.tex:863–869` | `a5/checks2_out.txt`: sine–sine family $\mathscr P'_{\sw}$ has $2\times 2$ block on $\{h_-,v_-\}$ and equals gauge image at $a=b=\pi/2$. | applied | Added caveat in both `main.tex` and `main2.tex` §1.4. |
| `III-11` | `main.tex:4547–4556`; `main2.tex:897–903` | `a7/t1_gauge.py` (Appendix H, G2): 4-parameter diagonal gauge group reduces to 2 parameters on $\mathcal L_{\sw}$ for connected-support coins; non-diagonal similarities not covered. | applied | Added parameter relation and diagonal-orbit scope caveat in both files. |
| `III-12` | `main.tex:4631–4635`, `4675–4681` | `a7/t3_algebra.py`: for $B_{\mathrm I}$ with $q_3$, coin $4p(1-p)=0$ whereas full-walk $4p(1-p)=0.8264$ on $4\times 3$; exact for $q_1$ since $[S,\widehat q_1]=0$. | applied | Added "$q_1$-only for the full walk" caveat to both $\mathcal L_q^{\mathrm{route}}$ and $\mathcal M_q^{\mathrm{alg}}$. |
| `III-13` | `main.tex:2762–2766`, `2878–2880` | Scaling argument (Appendix H, R5): O(1) mode overlap vs $1/N$ sector level spacing gives $\theta_c\propto 1/N$, crossover leakage $\propto N^{-2}$ [estimated]. | applied | Replaced "no universal leakage threshold exists" with "no size-independent leakage threshold is expected or found" + scaling support. |
| `III-14` | `main.tex:5016–5020` | `a7/t7_crot_sym.py`: anticommuting operator + commuting antiunitary mirror $\varphi\leftrightarrow\pi-\varphi$ on $(0,\pi)$. | applied | Added quarter-circle independence caveat for $C_{\mathrm{rot}}$. |
| `III-15` | `main.tex:4079`, `4196–4198`; `main2.tex:3528`, `3628–3630` | Inspection of TikZ `addplot` analytical expressions in `fig:level_dynamics`. | applied | Labeled `fig:level_dynamics` explicitly as "Schematic" in axis title and caption in both files. |
| `III-16` | `main.tex:4950–4952` | Counting check: $\binom{30}{1}\binom{30}{1}=900$ unordered $\{m,n\}$ with $m+n$ odd counts one branch in $(0,\pi)$ ($1800$ on full circle). | applied | Added `(counting one conjugate branch in (0,\pi); 1800 on the full circle)`. |
| `III-17` | (covered by `III-15` / `III-16` ordering; 17 rows total in §7.III table) | — | — | Note: §7.III has 17 rows in total; row 17 is listed below as `III-17`. |
| `III-17` (row 17) | `main.tex:1244`; `main2.tex:558–560` | Geometry of $D_4$: includes $\mathcal P_x,\mathcal P_y,\mathcal R$, diagonal reflection, anti-diagonal reflection, and $\pm 90^\circ$ rotations. | applied | Added anti-diagonal reflection and $90^\circ$ rotation to the square symmetry list in both files. |

*(Note: Terminology items in §4 were also applied wherever listed in §4/§7, including replacing "Axis area law" with "Charge rank-2 bound" at `main2.tex:2520`, replacing "regular spectrum" for $B_{\mathrm{II}}$ with "Poisson-like value from an unresolved spectrum", and stating the non-trivial local-charge content of integrability in place of bare "quantum Liouville / maximal abelian" phrasing.)*

---

### Tier — §7.IV Needs new computation (flagged with `\clnote`, claims not edited by inventing numbers)

| Item ID | Locations where `\clnote` was inserted | Status |
|---|---|---|
| `IV-1` | `main.tex:2525`, `4400`; `main2.tex:3396`, `3418`, `3768` | flagged 7.IV |
| `IV-2` | `main.tex:4001`, `4427`; `main2.tex:3426`, `3775` | flagged 7.IV |
| `IV-3` | `main.tex:4446`; `main2.tex:3781` | flagged 7.IV |
| `IV-4` | `main.tex:2285`, `2344` | flagged 7.IV |
| `IV-5` | `main.tex:2555` | flagged 7.IV |
| `IV-6` | `main.tex:2432` | flagged 7.IV |
| `IV-7` | `main.tex:5571`, `5580`; `main2.tex:3810`, `3816` | flagged 7.IV |

---

## 3. Discrepancies between verification checks and the audit

**Zero contradictions** were found on any Tier 1, Tier 2, or Tier 3 mathematical claim; every mandatory script (`a1/cages.py`, `a2/t4_morph.py`, `a2/t2_degeneracy.py`, `a2/t1_ipr_families.py`, `a3/check_flat.py`, `a4/t4_flat.py`, `a6/lstar_analytic.py`, `a7/t3_algebra.py`, `lead/cg_flat.py`, `lead/ipr_rmt.py`) reproduced the audit's exact numbers. Two minor sign/normalization details were noted and written in their exact verified forms:
1. **Gauge parameter sign (`main2.tex` Eq. `eq:Lstar` vs `main.tex` Eq. `eq:gauge`):** Because $W_{\alpha\beta} U_C W_{\alpha\beta}^\dagger = U_{\bar D_{\alpha\beta} C \bar D_{\alpha\beta}}$ has $\bar D_{\alpha\beta} = \diag(e^{+i\alpha/2}, e^{-i\alpha/2}, e^{+i\beta/2}, e^{-i\beta/2})$, matching $D(a,b) = \diag(e^{ia}, e^{-ia}, e^{ib}, e^{-ib})$ to $\bar D_{\alpha\beta}$ gives $a = +\alpha/2, b = +\beta/2$, whereas matching $D(a,b)$ to $D_{\alpha\beta}$ gives $a = -\alpha/2, b = -\beta/2$. Both files state the exact matching explicitly.
2. **Exact overlap formula at $p=0$ (`I-20`, `main.tex:4819–4823`):** Direct evaluation on finite $L$ confirms $\lvert\langle f_p, g_m\rangle\rvert = \frac{1}{L}\lvert\csc\frac{\pi(m+p)}{2L} + \csc\frac{\pi(m-p)}{2L}\rvert$ to $2\times 10^{-16}$ for $1\le p < L$ ($p+m$ odd), while at $p=0$ the $\sqrt{1/L}$ normalization of $f_0$ yields $\lvert\langle f_0, g_m\rangle\rvert = \frac{\sqrt 2}{L}\csc\frac{\pi m}{2L}$ (off by $1/\sqrt 2$ from plugging $p=0$ into the $p\ge 1$ formula, matching the audit's $0.300$ vs $0.424$ at $L=11$ / $m=3$).

---

## 4. Complete list of `\clnote` insertions

- **`main.tex` (10 insertions):**
  1. `sec:bellIIfull` opening (`IV-4`)
  2. `sec:bellIIfull` placement paragraph (`IV-4`)
  3. `sec:modcoin` recorded $\langle r\rangle$ table (`IV-6`)
  4. `sec:modcoin` $31\times 23$ sweep (`IV-1`)
  5. `sec:modbellfull` opening (`IV-5`)
  6. Ch. 9 small-$\theta$ bullet (`IV-2`)
  7. `fig:r_crossover` caption (`IV-1`)
  8. Ch. 9 Zone I lesson (`IV-2`)
  9. Ch. 9 Zone III lesson (`IV-3`)
  10. `\bibitem{spectralmapping}` & `\bibitem{konno}` (`IV-7`, 2 notes)
- **`main2.tex` (8 insertions):**
  1. `sec:numcrossover` $31\times 23$ table (`IV-1`)
  2. `sec:numcrossover` $19\times 13$ collage intro (`IV-1`)
  3. `sec:numcrossover` $\theta=\pi/32$ bullet (`IV-2`)
  4. `fig:r_crossover` caption (`IV-1`)
  5. `sec:anatomy` Zone I item (`IV-2`)
  6. `sec:anatomy` Zone II/III item (`IV-3`)
  7. `\bibitem{spectralmapping}` & `\bibitem{konno}` (`IV-7`, 2 notes)

---

## 5. Compile status (post-audit baseline)

- **`main.tex` $\to$ `main.pdf`:** Compiled cleanly (`pdflatex` $\times 2$, exit code `0`, 89 pages, 0 LaTeX errors, 0 undefined references, 0 overfull/underfull boxes; equation numbering preserved).
- **`main2.tex` $\to$ `main2.pdf`:** Compiled cleanly (`pdflatex` $\times 2$, exit code `0`, 42 pages post-audit before adding the new generalized-family chapter, 0 LaTeX errors, 0 undefined references, 0 overfull/underfull boxes; equation numbering preserved).
- No files in `QWProgramming/`, `JA_libs`, `Miguel_notes/scripts/`, or `Miguel_notes/Figures/` were modified.

---

## 6. Subsequent authorized addition in `main2.tex`

Per the user's explicit request following completion of the audit pass, a new Chapter 3 (*Exact Integrability of the Generalized Grover and Mirror-Symmetric Coin Family*) is inserted in `main2.tex` immediately before the Integrability Breaking chapter (which becomes Chapter 4), adhering strictly to all mathematical-rigor criteria established in `AUDIT_main_main2.md`.
