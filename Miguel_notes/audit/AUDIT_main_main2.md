# Status (updated 2026-11-29, after the corrections were applied)

| | |
|---|---|
| Audit (§0–§7, Appendices A–H) | Done on the 28 Nov versions: `main.tex` 5524 lines, `main2.tex` 3706 lines. |
| Corrections | **Applied** by an external agent following the brief below. Log: `audit/APPLIED_CORRECTIONS.md`. |
| Tiers 7.I / 7.II / 7.III | All 26 / 11 / 17 items logged as applied and verified. The agent reports no disagreement with the audit. |
| Tier 7.IV | **Still open.** All 7 items are flagged in the `.tex` with `\clnote{Audit 7.IV-k: ...}`: 11 notes in `main.tex`, 8 in `main2.tex`. |
| Compilation | Clean. Both files were rebuilt independently (pdflatex ×2): 0 errors, 0 undefined references, 0 over- or underfull boxes. `main.pdf` has 96 pages, `main2.pdf` 55. |
| New material | `main2.tex` has a **new, unaudited Chapter 3** (lines 2991–4153). See §8. |
| Line numbers | The line numbers in §2–§7 and the appendices refer to the **28 Nov** versions and are now stale. Locate passages by content, or use the line numbers in `APPLIED_CORRECTIONS.md`. |

What remains open is listed in §8.4.

---

# Task brief for an agent applying this audit

> **Executed 2026-11-29.** This brief is kept for the record and for any re-run. Its outcome is reviewed in §8.

*Read this whole brief before touching any file. It is self-contained.*

## Goal
Apply the corrections in **§7 (Correction guide)** of this audit to
`Miguel_notes/main.tex` and `Miguel_notes/main2.tex`, in the order of the tiers
below. Every edit must be verified first and must be reviewable on its own.

**The audit is a list of claims to verify, not a list of instructions to obey.**
It was produced by several AI auditors. Most findings were re-checked, but not
all of them, and some line numbers are approximate. If you cannot reproduce an
item, do not apply it: flag it.

## Permissions and hard rules (from the repo's `CLAUDE.md`, which overrides this brief)
1. Edit only `Miguel_notes/main.tex` and `Miguel_notes/main2.tex`, and only
   because the user has explicitly authorised it for this task.
   - Do **not** modify `QWProgramming/`, `JA_libs`, `Miguel_notes/scripts/`, the
     figure data in `Miguel_notes/Figures/`, or any other `.tex` file.
2. **Do not commit.** Commits are made by the repository owners. Work on a new
   branch (e.g. `audit-corrections`) and leave the changes uncommitted, or as a
   patch per item if asked.
3. Notes left inside a `.tex` instead of an edit must use `\clnote{...}` or
   `\cpnote{...}`.
   - First check the macro is defined in that file's preamble. If it isn't,
     add one minimal definition and say so in your report.
   - Do not use `fixme`; it is incompatible with revtex.
4. Do not invent results. Write only statements that §7 provides and that you
   have verified, or that follow by direct algebra you show in your report.
   - Do not add new numerical values unless you computed them yourself with
     the protocol below.
5. Keep the notes' conventions:
   - sites `1..N_x × 1..N_y`;
   - coin order `(R,L,U,D)`;
   - `U = S(I⊗C)`, coin first;
   - stay-and-reverse walls with amplitude `+1`;
   - coherent basis order `(h_+, v_+, h_-, v_-)`.
   Do not use the `QWMisc` order `{U,D,R,L}` in the notes.
6. Do not restructure chapters, rename labels, or change equation numbering
   unless an item requires it.

## Inputs
- This file. Sections 1–6 summarize the findings. §7 holds the corrections:
  - 7.I: replace;
  - 7.II: drop;
  - 7.III: add caveat;
  - 7.IV: needs new computation.
  Appendices A–H give the step-by-step derivation behind each item.
- Verification scripts in `Miguel_notes/audit/scripts/<folder>/`. Folders map to
  appendices as: `lead`→A, `a5`→B, `a6`→C, `a1`→D, `a2`→E, `a3`→F, `a4`→G, `a7`→H.
  - They need only Python 3 and numpy (scipy is not available).
  - Run each script from its own folder, since some load a sibling file by
    relative path.
  - Paths written inside the appendices as `scratchpad/audit/<folder>/` refer
    to these same folders.

## Scope, by tier
| tier | §7 group | what to do |
|---|---|---|
| 1 | **7.I Replace** (I-1 … I-26) | Verify, then edit. Use the given LaTeX, adapting only labels and references to the surrounding text. |
| 2 | **7.II Drop** | Verify that the statement is wrong or unsupported, then remove it. Also find and fix every sentence, caption, lesson box, table cell or figure annotation that depends on it (search both files for the key phrase and the numbers involved). |
| 3 | **7.III Add caveat** | Add the stated hypothesis or caveat in one sentence or clause. Do not hedge anything beyond what the item says. |
| — | **7.IV New computation** | **Out of scope.** Do not edit these claims. Instead insert a `\clnote{Audit 7.IV-n: needs recomputation, see audit}` at each location, and list them in your report. Decisions here belong to the authors. |

The same claim often appears in both files: main2 condenses main. Apply each
item to every occurrence, and list all locations you changed.

## Per-item protocol
For each item ID (e.g. `I-5`, `II-3`, `III-7`). The 7.II and 7.III tables have
no printed IDs: number their rows II-1, II-2, … and III-1, III-2, … in table
order.
1. **Locate.** Find the passage in each file. Line numbers are approximate
   (28 Nov versions), so search by content. If you cannot find it, report
   "not found" and move on.
2. **Verify.** Reproduce the audit's finding before editing, by one of:
   - running the relevant script from the appendix and checking the printed
     value;
   - re-deriving the algebra yourself, writing the steps in your report;
   - for pure wording items (terminology, labels), confirming the passage says
     what the audit quotes.
   If your result disagrees with the audit, **do not edit**: record the
   discrepancy.
3. **Edit.** Make the smallest change that implements the item. Keep the
   surrounding style. Do not touch unrelated text.
4. **Check.** Compile the edited file and confirm:
   - no new LaTeX errors;
   - no new undefined references;
   - no unintended change in equation numbering.
   Compile with whatever toolchain built the existing PDFs (e.g.
   `pdflatex main2.tex` twice).
5. **Log.** Add one row to the report table below.

**Mandatory re-verification before applying.** These items rest on a single
sub-auditor's computation, not an independent re-check. Run their scripts and
reproduce the numbers before using them:
- "357 per sector, not 700" (I-15, script folder `a4`);
- the exact L* closed forms for P, B_I and B_II (I-19, `a6/lstar_analytic.py`);
- the overlaps 0.088 and 0.169 (I-6, `a2/t4_morph.py`);
- the single linear relation among the +1 cages (I-3, `a1/cages.py`);
- the flat-state entropy weights and the log₂3 supremum (I-5, `a3/check_flat.py`);
- the commensurate surviving ±1 states (7.III, `a4`, or `lead/cg_flat.py`);
- the coprime-degeneracy examples 4×3, 6×5, 9×4 (I-9, `a2/t2_degeneracy.py` or `a3/check_degenerate.py`);
- the "q₁-only" caveat for the label-algebra formulas (7.III, `a7/t3_algebra.py`).

## Stop conditions
Stop and report instead of continuing if:
- an item would require changing a result the audit lists as correct in §5;
- your verification contradicts the audit on any tier-1 item;
- an edit cascades into more than about 3 dependent passages you are unsure about;
- either file stops compiling and you cannot fix it within the item's own change.

## Deliverables
1. The edited `main.tex` and `main2.tex` on the branch, uncommitted, with both
   PDFs compiling.
2. A report `Miguel_notes/audit/APPLIED_CORRECTIONS.md` containing:
   - a table: `item ID | file:line(s) changed | verification (script + value, or "algebra in §x") | status (applied / skipped: not found / skipped: not reproduced / flagged 7.IV) | notes`;
   - the full list of discrepancies between your checks and the audit;
   - the list of `\clnote` insertions;
   - a `git diff --stat`, and the compile log status for both files.
3. No other files changed.

## Not to do
- Do not "improve" passages the audit did not flag.
- Do not apply terminology changes beyond the tables in §4 and §7.
- Do not delete figures or data files. If a figure annotation must change
  (e.g. the θ = 0 point in the main2 crossover figure, item 7.II), edit only
  that annotation or plotted coordinate in the TikZ source, and say so.
- Do not resolve 7.IV items by choosing a number yourself.

---

# Mathematical audit of `main.tex` and `main2.tex` (Miguel_notes)

*Date: 2026-11-29. Files audited as of 28 Nov 2026: `main.tex` (5524 lines, "Discrete-Time Quantum Walks in a Rectangular Billiard: consolidated notes") and `main2.tex` (3706 lines, "The Rectangular Grover Billiard: Exact Integrability and Quantum Chaos").*

## 0. Scope, method, conventions

**What was audited.** Every mathematical and physical claim in both files: definitions, identities, "exact results", proofs and derivations, closed forms, dimension and multiplicity counts, spectra, symmetry statements, "iff" claims, limits, benchmark constants, and the physical interpretations asserted to follow from the math. Figure captions and the numbers in TikZ figures and tables count as claims. Recorded numerical results were checked only where cheap, or where a mathematical claim depends on them. Most of them were reproduced anyway; see the appendices.

**Method.** Each claim was restated, derived by hand step by step, and then checked numerically. The numerical checks used an independent numpy reimplementation of the walk exactly as the notes define it:
- sites Ω = {1..N_x}×{1..N_y};
- coin order (R,L,U,D);
- U = S(I⊗C), coin first;
- stay-and-reverse walls with amplitude +1.

Tests used small and moderate rectangles: coprime and commensurate, odd and even sides, squares, and degenerate strips (1×N). The largest were 31×23 (D = 2852) and 41×29. The work was split into eight blocks (Appendices A–H). Every finding marked as important below was re-derived or re-run independently by the lead auditor. Notes on the implementation:
- QWProgramming/QWMisc was **not** used. It uses the coin order {U,D,R,L} and sites 0..a, and the notes are self-contained in their own conventions.
- The only point where the code matters is the Bell coin (§2, item 9).

**Verdict legend.**
- CORRECT.
- CORRECT WITH CAVEAT: a missing hypothesis, an edge case, or a supremum stated as if attained.
- INCORRECT: a counterexample or corrected statement is given.
- UNSUPPORTED: asserted without proof and not established here.
- MISLEADING: the math is right but the interpretation or terminology is overstated or wrong.

**Scripts** (reproducible; each prints its checks): `Miguel_notes/audit/scripts/<block>/`, copied from the scratchpad.

**Convention differences found.**
1. Quasienergy sign. main.tex (l.197–203) uses ε = −φ, consistent with CLAUDE.md. main2.tex (l.263–266) calls φ = arg λ itself the quasienergy. This is harmless for statistics but should be unified.
2. main2 uses V₀ (l.3036) without defining it; the definition is in main.tex l.2363.
3. main2 writes the time reversal as 𝒞†𝒥K in Ch. 3 and as 𝒞†P₀K in Ch. 1. Both are valid for C_G(θ) only because C = Cᵀ **and** [C,J] = 0, which should be stated.
4. The two parametrizations of the gauge, D_{αβ} and D(a,b), are the same family with a = −α/2. The text never says so.

---

## 1. Overall assessment

**The algebraic core of both documents is correct.** The following were verified analytically and to machine precision (errors ~1e−15) on many sizes:
- the shift, its unitarity, the reversal identity 𝒥S𝒥 = S⁻¹ and the D₂ reflections;
- the half-site standing-wave sectors and their completeness;
- the 16-cell leakage identity and the two-phase gauge identity;
- the Grover sector blocks U_mn, their characteristic polynomial and dispersion cos φ = −(c_x+c_y)/2, the four eigenvectors with normalizations, and the flat-band multiplicities n(+1) = N+N_x+N_y and n(−1) = N−N_x−N_y+2;
- the method-of-images isometry onto the even sector of the 2N_x×2N_y torus;
- the local charges I_x, I_y and their commutation relations, and the quartic operator identity;
- the closed-form dispersive IPR, 5/4 + [δ²(1+cos²φ)+δ⁴]/(2 sin⁴φ);
- the Schmidt decomposition and coin-entropy formulas;
- the deformed coin C_G(θ), its exact gauge-minimized leakage ½ sin²θ, and all its surviving and broken symmetries;
- every θ > 0 ⟨r⟩ table entry in main2.

**The problems sit in four places:**
1. Statements about degenerate eigenspaces, where the quantity reported (IPR, entanglement) depends on the basis.
2. Bounds or suprema presented as attained values, and families of states that were left out.
3. A few outright wrong sentences or formulas: around 20 items in total, listed in §3.
4. Terminology and physical framing that overstate what the math shows. The words in question are "quantum Liouville integrability", "maximal abelian", "acoustic", "gyrotropic/Coriolis", "side ratio", "area law", "inverse duality", "locks at 0.531" and "proves both charges broken".

None of the errors found invalidates the central result that the rectangular Grover walk is exactly solvable in sectors of dimension ≤ 4 built from the geometry. Several of them, however, change what that result means (see §2).

---

## 2. Cross-cutting findings (most important first)

1. **Integrability here is mirror symmetry, and it is not specific to Grover.** (Appendices B §A5-35 and D, finding 5; re-derived by the lead.)
   - In the coherent basis σ_x = diag(1,1,−1,1) and σ_y = diag(1,1,1,−1). Their joint eigenspaces are span{h₊,v₊}, {h₋} and {v₋}. Hence
     **𝓛_SW(C) = 0 ⇔ [C,σ_x] = [C,σ_y] = 0 ⇔ 𝒫_x and 𝒫_y are both symmetries of the full walk.**
   - So the 16-cell test is necessary and sufficient. main.tex Ch. 4 says only "sufficient" (l.1169), and its lesson box (l.1235–1240) presents SW sectors and the parities 𝒫_x, 𝒫_y as independent labels, which is false for this pair. main2 Ch. 2 does state the link with mirror symmetry.
   - Consequence: **every** homogeneous coin that commutes with both local mirrors gives a walk that is exactly solvable in blocks of dimension ≤ 4, and it has the same local charges I_x, I_y. These commute with U_C for every such coin; a random coin of that class still gives sectors of dimension ≤ 4.
   - What is genuinely Grover-specific is: the flat bands at ±1 and their plaquette cages; the simple dispersion cos φ = −(c_x+c_y)/2; and the absence of any parameter.
   - The chapters present "integrability" as a Grover property. It is a property of the mirror-symmetric coin class.

2. **"Complete / quantum Liouville integrability" and "maximal abelian subalgebra of dimension D" are true but vacuous as stated.**
   - For any finite unitary, its spectral projectors together with a basis splitting its degeneracies give a maximal abelian algebra of dimension D.
   - The non-trivial content, which the notes should state as the definition, is:
     - two strictly local (nearest-neighbour), Hermitian charges built without diagonalizing U;
     - which are not functions of U;
     - which reduce U to blocks of dimension ≤ 4, independent of N.
   - main2 l.1167–1170 is also incorrect as written. I_x and I_y alone generate an algebra of dimension N+N_x+N_y (the number of sectors), not D; U must be added. main.tex l.2858 states this correctly.

3. **Basis dependence in degenerate eigenspaces.** Several results report the IPR or entanglement of eigenvectors that `np.linalg.eig` returned inside degenerate eigenspaces. Those values are not properties of the eigenspace. This affects:
   - the "swap-mix" red circles in the IPR figure (main2 ~1868–1878);
   - the "rank-4 jumps toward 1.79 bits" on 20×15 (main2 2278–2287). The same data violate the advertised S_x < 1 (values up to 2.16);
   - the "exact entanglement quantization" of the cages. The λ = ±1 eigenspaces are 767- and 661-fold degenerate on 31×23, and the cages are non-orthogonal vectors in them.
   - What is basis-independent, and should replace these statements:
     - the quadrupole d is dark on the entire λ = +1 eigenspace, so S_cp ≤ log₂3 there;
     - any I_x eigenvector has S_x ≤ 1;
     - resolving the joint (I_x, I_y, U) eigenbasis, which is non-degenerate (checked), puts every state on its analytic curve.

4. **Degeneracies are governed by number theory, not by "side ratio" or plain coprimality.**
   - 3×2 and 21×14 have the same ratio but different spectra.
   - Exact dispersive degeneracies occur on coprime rectangles (4×3, 6×5, 9×4, 16×9…; 123 coprime rectangles up to 40×40). They come from rational relations among cosines, e.g. cos(π/5) − cos(2π/5) = ½. In every coprime case found, the partners lie in different D₂ sectors.
   - On 20×15, only 2 of the 12 in-sector zero gaps come from the "swap" mechanism the text gives.
   - 31×23 and 19×13 are degenerate-free because both sides are primes ≥ 7. Proof (Appendix F, E20): a degeneracy requires cos(πm/p) − cos(πm′/p) ∈ ℚ(ζ_p) ∩ ℚ(ζ_q) = ℚ, and for p ≥ 7 the cosines are linearly independent over ℚ.
   - The ±π/2 states exist iff g = gcd > 1, exactly g−1 of them. This is proved correctly in the text.

5. **RMT-class assignments and benchmarks.**
   - (a) The rule "reversing antiunitary with A² = +1 ⇒ COE" has content only for a structured (local, geometry-built) A. Every unitary admits some A² = +1 reverser, namely K in its own eigenbasis.
   - (b) **The N·IPR ≈ 1.50 "COE" benchmark is basis-dependent.** It requires a site-local reverser. With the non-local reverser 𝒞†P₀K that the notes construct, the Gaussian benchmark in the site basis is 5/4. Random 𝒞†P₀K-real vectors give 1.2497 against 1.5002 for K-real vectors (lead, `ipr_rmt.py`).
     - For C = Cᵀ with [C,J] = 0 (Grover, C_G(θ)), the site-local reverser 𝒞†𝒥K exists, so 1.50 is right for the Grover family. The text should say why.
   - (c) For real walks without a structured reverser (B_II), the chaotic reference is β = 2 (≈ 0.60), not COE. main.tex never says so.
   - (d) The (0,π) window is justified only when a commuting antiunitary pairs ε ↔ −ε inside each sector. That holds for Grover and C_G(θ) via 𝒫_xK, but it must be checked per coin.

6. **The crossover chapter overstates what the data show** (Appendix G).
   - The θ = 0 point of the crossover figure (main2 l.3575) is the Poisson constant plotted as data. The tabulated θ = 0 values (0.411, 0.334) use a different symmetry resolution (𝒫_x,𝒫_y) from every θ > 0 entry (ℛ only). ℛ-resolved processing gives 0.370 (31×23) and 0.385 (19×13).
   - The small-θ jump is attributed to acoustic avoided crossings. In fact, at θ = π/32 about half of all ratios come from the melted flat-band fans near 0 and π. The acoustic window alone is still at 0.451.
   - "Locks at 0.531" is overstated. 41×29 gives about 0.52 for θ/π ∈ [0.25, 0.4] and 0.506 at 0.45π. The deficit at 0.45π is reproducible across sizes. Error bars are about 1.3× too small because consecutive ratios are correlated, and about 1.8× at π/2, where the spectrum is mirror-duplicated.
   - "Breaking one charge never produces chaos" is true but not proved by the "Liouville counting" offered. The valid proof is that each conserved-I_y sector is a single-channel 1D cavity: the Bloch determinant is degree ±1 in e^{ik}, so each sector is a rigid ladder (⟨r⟩ ≈ 0.82 inside one sector). ⟨r⟩ ≈ 0.39 appears only when N_y+1 ladders are superposed.
   - On commensurate rectangles, exact ±1 eigenstates survive for every θ (e.g. 8 of each on 6×4, 15 on 20×15; lead reproduced). So "the four special states survive, all cages melt" holds as stated only for coprime sides.

7. **Bounds stated as attained, and missing families** (main2 IPR and entanglement sections).
   - 5/4 is a floor attained only when g > 1. It fails for mixtures within degenerate eigenspaces (≈ 1.02 on 20×15).
   - The upper envelope and the 9/4 cusp are never attained at finite size. The slope ±3 is per radian.
   - Even sides produce exactly uniform eigenstates (N·IPR = 1) at φ = ±2π/3, for (0,N_y/2), and at ±π/2 when both sides are even. "Every single curve derived" misses them. The point (2π/3, 1.000) is visible in the figure data and unexplained.
   - The summary boxes' range IPR ∈ [5/(4N), 9/(4N)] contradicts the section's own axial (down to 1/N) and m = N_x/2 (down to 9/(8N)) formulas. 44 of 492 states on 19×13 fall below 5/(4N).
   - The coin-entropy ceiling 3/2 is a supremum, not attained on coprime rectangles. The "V-cusp" of S_min is a log-cusp with a vertical tangent.

8. **Other standing-wave families exist.** The shift does not fix the transverse factor. A second, complete, S-invariant "sine–sine" family has allowed block {h₋,v₋}, and it is the gauge image of 𝒫_SW at a = b = π/2. ZGZ (Z = diag(1,−1,1,−1)) has 𝓛_SW = ½ but is exactly solvable, and L* catches it. Statements like "only h₊,v₊ share an envelope" hold for 𝒫_SW only.
   - Also on gauges: the general diagonal gauge has 4 parameters (α, β, an axis phase, and a global phase), not 2. This is harmless: L* over the 2-phase family equals the minimum over all diagonal gauges for coins with connected support. Non-diagonal similarities are not covered, so L* > 0 excludes only diagonal-gauge images.

9. **Bell coin attribution (main.tex l.1650–1668).** QWMisc.wl:292 has the Bell states as **columns** (Φ± = U±L, Ψ± = D±R), not rows. In (R,L,U,D) the code's coin is B_IIᵀ, not B_II.
   - This is spectrally harmless. For every coin, (S𝒞ᵀ)ᵀ = (SP₀) U_C (SP₀)⁻¹, using P₀SP₀ = S⁻¹ and [P₀,𝒞] = 0. So spec U_{Cᵀ} = spec U_C, and the IPRs are equal. This also explains the text's observation that B_IIᵀ gives "the same IPR picture".
   - "A regular spectrum" for B_II is MISLEADING: ⟨r⟩ = 0.392 is not sector-resolved, and the walk has an exact, unexplained quartet structure. The quartet subspace has dimension exactly 4(N_x−1)(N_y−1), with a bulk origin in the Bloch identity U(k+(3π/2)(1,1)) = iMU(k)M, M = diag(1,−1,−1,1).

---

## 3. Errata table (definite errors and needed corrections)

*Ready-to-paste replacement texts, and the split into replace / drop / add caveat / needs new computation, are in §7.*

| # | file:line | statement | problem | correction |
|---|---|---|---|---|
| 1 | main2:1167–1170 | I_x, I_y "generate a maximal abelian subalgebra of dimension D" | they generate dimension N+N_x+N_y | {I_x, I_y, U_G} generate it (as main:2858 says) |
| 2 | main:3369–3372 | ψ± "excite the quadrupole a−b whenever c_x ≠ c_y" | monopole/quadrupole swapped: the a−b coefficient is ±2i sin φ ≠ 0 always; the a+b coefficient is c_y−c_x | "ψ± always carry the quadrupole d; they carry the monopole s only when c_x ≠ c_y" |
| 3 | main2:1529–1533 | the cages "account for" n(+1), u⊗d listed among "compact cages" | (N_x−1)(N_y−1)+2(N_x−1)+2(N_y−1)+4 = N+N_x+N_y+1 vectors for an (N+N_x+N_y)-dimensional space; u⊗d is extended | state the single relation (checkerboard-signed sum = 0), as main:3451–3454 does; call u⊗d extended |
| 4 | main2:2272–2274 | ρ_coin(Φ⁻) = ½\|d⟩⟨d\| + … | vertex signs cancel in ρ_coin; no compact λ = −1 state contains d (rank of 1⊗\|d⟩⟨d\| on E₋₁ is 1, range u⊗d) | ρ_coin(Φ⁻) = ½\|s⟩⟨s\| + ¼\|h₋⟩⟨h₋\| + ¼\|v₋⟩⟨v₋\| (still 1.5 bits) |
| 5 | main2:2275–2277 | resolved flat states: S ∈ (0, 1.5], "d dark at +1, s dark at −1" | both ψ^(±1) contain a+b ∝ ff⊗s; d is dark at both; equal weights at cos²(k/2) = cos²(q/2) = 1/3 (+1) or 2/3 (−1) | S_cp ∈ [0, log₂3), sup 1.585 (19×13 reaches 1.5817) |
| 6 | main2:1911–1913 | panels (a), (b), (c) "mutually orthogonal" | \|⟨a\|c⟩\| = 0.088, \|⟨b\|c⟩\| = 0.169 | "linearly independent eigenvectors of λ = +1; (a) ⊥ (b) only" |
| 7 | main2:2809–2821, 2840–2867 | dispersive IPR ∈ [5/(4N), 9/(4N)] and the generic N·IPR formula for all bands | axial modes reach 1/N, m = N_x/2 modes 9/(8N) | restrict the formula to m ∉ {0, N_x/2}, n ∉ {0, N_y/2}; give the full range [1/N, 9/(4N)) |
| 8 | main2:1539–1546, 1652–1656 | "every single curve" derived | uniform N·IPR = 1 states at ±2π/3 and ±π/2 (even sides) missing | add them |
| 9 | main2:1868–1878; card 1815–1816 | zero gaps from swap pairs; coprime ⇒ "every dot on Eq. (iprclosedform)", no degeneracies | swaps explain 2 of 12 (20×15); coprime rectangles can be degenerate; axial dots follow Eq. (ipraxial) | see §2, item 4 |
| 10 | main2 Fig. 2 caption (~2519–2527) | each garland "carries N_y modes" | 2N_y labels, 4N_y eigenstates (24+9·52 = 492) | fix count |
| 11 | main:682–685 | "any ± mixing in the full walk must come from the coin" | the bulk shift maps f_m h₊ → cos k f_m h₊ + sin k g_m h₋ | "at fixed envelope, channel changes come from the coin" |
| 12 | main:920–926 | identity coin is "the most degenerate integrable walk" | C = J is in the solvable family and gives U² = I (max multiplicity 82/140 on 7×5 vs 12) | remove or qualify |
| 13 | main:1169, 1235–1240 | 16-cell test "sufficient"; SW and parity labels independent | it is iff; and ⇔ [C,σ_x] = [C,σ_y] = 0 | see §2, item 1 |
| 14 | main:1650–1668 | QWMisc Bell coin rows are Bell states → B_II | columns are; code's coin is B_IIᵀ | fix attribution; add the isospectrality identity |
| 15 | main2:3575 (figure), 3270, 3313 | θ = 0 crossover point 0.386 ± 0.010; 0.411 / 0.334 | 0.386 is the Poisson constant, not data; θ = 0 values use different symmetry resolution from θ > 0 | recompute with ℛ-only resolution (0.370 on 31×23, 0.385 on 19×13) or state the difference |
| 16 | main:4370 | "~700 new dispersive levels per sector" | ≈ 357 per sector (≈ 714 total) | fix |
| 17 | main:4363 | "from Poisson (0.386) to COE (0.486)" | 0.486 is the measured value; COE = 0.531 | fix label |
| 18 | main2:3294–3300 (and main) | IPR cloud's lower edge raised from 1.25 to 1.50 | 5th percentile stays ≈ 1.244 at π/3 (finite-N random-wave fluctuation) | "the mean moves to ≈ 1.5" |
| 19 | main:4162–4172 | "normally levels shift only quadratically" | for unitary perturbations, first-order shifts are generic; here they vanish because 𝒫_x𝒱𝒫_x = −𝒱 | rephrase |
| 20 | main:2174–2180 | terminal eigenvalue −i with multiplicity N_x (compass Fourier) | total n(−i) = N_x+N_y | fix before any statistics |
| 21 | main:2233 | "relabeling of those mode sectors does not reduce this value" (B_I) | undefined and unproved | define and prove, or drop |
| 22 | main:1286–1291, 1643–1648, 1695–1711 | L* for P, B_I, B_II given as numerical upper bounds | exact: L*(P) = ½, L*(B_I) = ¼, L*(B_II) = ½ (closed forms in Appendix C) | state as exact; L*(F_p) = 0.07322 ≈ (2−√2)/8 (numerical) |
| 23 | main ~4760 (overlap asymptotics) | asymptotic overlap formula | off by √2 at p = 0 (exact 0.300 vs 0.424 at m = 3) | restrict to p ≥ 1 |
| 24 | main2:263–266 vs main:197–203 | quasienergy definition | opposite signs | unify (ε = −arg λ per CLAUDE.md) |

---

## 4. Terminology and physical framing (MISLEADING, math is right)

| term (location) | issue | suggested replacement |
|---|---|---|
| "complete quantum Liouville integrability", "maximal abelian subalgebra" (both files, Ch. 2 / 7, lesson boxes) | vacuous for finite unitaries (§2, item 2) | "exact reduction by two local, geometry-built charges to sectors of dimension ≤ 4" |
| "lattice acoustic wave equation" (main2:1497–1510) | holds only on the (2N−2)-dimensional H_disp; a true leapfrog wave equation (c² = ½) only after χ_n = (−1)ⁿψ_n, i.e. near φ = π | state the restriction and the staggering |
| "Kelvin's method of images", "Huygens" | fine as analogy; the math is an exact isometry onto the even sector of the 2N_x×2N_y torus | keep the math, soften the names |
| "gyrotropic / Coriolis deflection" (main2:2921; main 3568–3576) | those are handed (antisymmetric) couplings that break reciprocity and time reversal; C_G(θ) is symmetric and keeps A² = +1 | "symmetric dipole rotation h₋ ↔ v₋" |
| "side ratio N_x/N_y" (main2 §1834ff.) | the controlling variable is gcd and the arithmetic of N_x, N_y | "commensurability / arithmetic of the sides" |
| "inverse duality" IPR ↔ S_cp (main2 2158, 2176, 2251) | monotone relation at fixed φ for interior modes only; axial modes are counterexamples (Spearman −0.62 overall) | "anticorrelation at fixed φ for interior modes" |
| "axis area law" (main2 card 2429) | the bound comes from a conserved one-body operator, not an area law | "charge-imposed rank-2 bound" |
| "exact entanglement quantization" of cages | values of particular vectors in huge degenerate spaces | state the basis-independent bound S_cp ≤ log₂3 on E₊₁ |
| "explains precisely why the rotation breaks integrability" (main:2823–2832) | the map shows loss of 𝒫_SW (and its diagonal-gauge images), not loss of every integrable structure | rephrase |
| "no universal leakage threshold exists" (main:2718–2720) | the appendix says "not established"; a scaling argument (θ_c ∝ 1/N, so leakage at crossover ∝ N⁻²) supports "no size-independent threshold is expected" | add the argument or soften |
| "regular spectrum" for B_II (main:2246, 2298–2305) | sectors unresolved; hidden quartet structure | "Poisson-like value from an unresolved spectrum" |
| "chaos is not reached" for modified Bell (main:2512, 2605) | rests on a restricted symmetry search on one 7×5 rectangle | qualify |
| "proves both charges broken", "time-reversed loops lock the plateau at 0.531" (main 4387–4412; main2 3640–3649) | overstated; the mechanism for β = 1 is that A² = +1 gives a basis where U is symmetric | rephrase |
| level-dynamics figure (main2 3380–3503; main 4014–4159) | the trajectories are hand-written formulas, not computed data | label as schematic |
| σ_x, σ_y called "projectors" (main2 Ch. 2) | they are reflections (σ = 1 − 2P) | fix |
| h₋ and v₋ each called "irreducible" | together they form the 2-dimensional E irrep of C₄ᵥ | fix |

---

## 5. What is solid (can be cited as proven)

- **Shift.** Shift algebra, reversal, the D₂ (D₄ on squares) reflections, Tr ℛ = 0, the spectrum of S and the period 2·lcm (all in Appendix A).
- **Standing-wave sectors.** Completeness of the sector decomposition; the leakage identity 𝓛_SW = ¼ Σ_forbidden |C̃_ij|² and its "iff"; the two-phase gauge identity.
- **Time reversal.** A = 𝒞†P₀K with A² = +1 for symmetric coins; additionally A′ = 𝒞†𝒥K when [C,J] = 0.
- **Grover.**
  - Blocks, dispersion, eigenvectors and normalizations.
  - Flat-band counts n(+1) = N+N_x+N_y and n(−1) = N−N_x−N_y+2, on all sizes including 1×1 and 1×4.
  - The images isometry, and I_x, I_y local and Hermitian with [I_x,I_y] = [I_x,U] = [I_y,U] = 0.
  - The quartic identity (U²−1)[U²+(I_x+I_y)U+1] = 0.
  - All cage vectors are exact eigenvectors; the +1 family has rank n(+1) with exactly one relation, and the −1 family plus u⊗d spans E₋₁.
- **IPR and entanglement.**
  - The closed-form IPR chain and the axial and m = N_x/2 formulas.
  - "±π/2 states iff gcd > 1, exactly g−1".
  - The Schmidt decomposition, S_cp, S_x = h₂(w_c), S_y = h₂(w_d), the majorization argument, and the garland law.
  - 31×23: 767 / 661 / 712 levels, sector counts 191/176/180/165, no degeneracies (proved), and the log van Hove DOS ρ(x) = (2/π) sin(πx) K(sin πx).
- **Deformed coin C_G(θ).** Unitarity, symmetry, coherent form, L* = L = ½ sin²θ (exact minimization redone), M_dir = cos²θ, every surviving and broken symmetry, U(π−θ) = −Γ̂U(θ)Γ̂, V₀UV₀† = iU at θ = π/2, the splash overlap formula, the linear fan-out of the flat bands, and all θ > 0 ⟨r⟩ values in main2 (reproduced exactly).
- **main.tex appendices.** Gauge appendix, label-algebra escape formula (with the caveat for q₂, q₃), uniform/checkerboard subspaces, moving vs flip-flop correspondence U_mov = −𝒬U_ff𝒬† with its D₄ label swap, the legacy ⟨r⟩ path (reproduced to six decimals), and the D₄ sector dimensions on squares.

---

## 6. Not verified

- **Post-application:** the new Chapter 3 of `main2.tex` (*Exact Integrability Beyond the Standard Grover Coin: Mirror-Symmetric and Gauge-Twisted Families*), added after this audit, has not been audited at all (see §8.3).
- The restricted symmetry searches (B_II, modified Bell) were not rerun.
- The modified-Grover ⟨r⟩ table in main.tex was not recomputed. Only spot checks and endpoints were done for modified Bell.
- Wall pre-test corner phases (main ~4770–4803) were not recomputed.
- Some IPR figures were not reproduced pixel by pixel. Their data files were checked where relevant.
- References: Atas et al. (PRL 110, 084101, 2013) and the Zanardi papers are correctly attributed. The Konno–Sato–Segawa–Shikano entry (author list, pages) and the Higuchi–Segawa–Suzuki arXiv number could not be confirmed from memory and should be checked.

---

## 7. Correction guide: what to fix, what to drop, what needs new work

Yes, every problem found can be corrected. None of them touches the central exact results. They fall into four groups:

- **I. Wrong but salvageable.** A corrected statement exists, and the replacement text is given below.
- **II. Plainly wrong or unsupportable: drop.** There is nothing true to keep, or the true content is already stated elsewhere.
- **III. True but missing a hypothesis or caveat.** Keep the statement and add the condition.
- **IV. Cannot be fixed by rewording.** A new computation is needed before any claim is made.

The replacement texts use the notes' own macros and notation. Line numbers refer to the 28 Nov versions.

> **Update 2026-11-29:** tiers 7.I–7.III have since been applied to both `.tex` files. Tier 7.IV is flagged with `\clnote` but not resolved. The per-item record is in `audit/APPLIED_CORRECTIONS.md`, and §8 has the review.

### 7.I — Wrong but salvageable: replace

**I-1. main2:1167–1170 (overview item "Local commuting charges").** Replace the last clause with:
```latex
Folding the torus quasi-momenta yields two explicit nearest-neighbor Hermitian
integrals of motion \(\mathcal I_x\) and \(\mathcal I_y\). Their joint
eigenvalues label the \(N_xN_y+N_x+N_y\) standing-wave sectors one-to-one;
together with \(U_G\) they generate a maximal abelian algebra of dimension
\(D=4N_xN_y\).
```

**I-2. main:3369–3372 (monopole/quadrupole content of the acoustic states).** Replace with the exact statement below. It is stronger than the original, and the lead re-derived it and checked it numerically.
```latex
In \(\ket{\psi_{mn}^{(\pm1)}}\) the wall-even part lies purely along
\(\ket{a_{mn}}+\ket{b_{mn}}\propto\ket s\). The acoustic branches carry the
quadrupole with weight exactly one half for every mode,
\(|\langle f_mf_n;d|\psi^\pm_{mn}\rangle|^2=\tfrac12\) (since
\(2e^{\pm i\varphi}+c_x+c_y=\pm2i\sin\varphi\)), and the monopole with weight
\((c_y-c_x)^2/(8\sin^2\varphi)\), which vanishes iff \(c_x=c_y\).
```
Also drop or reword any "monopole pressure drives the sound wave" sentence that relies on the old version (main Ch. 7, around the same lines; main2 Ch. 2 multipole section). Every dispersive state is half quadrupole.

**I-3. main2:1529–1533 (caging count).** Replace "Together with … account geometrically for both exact multiplicities" with:
```latex
The \((N_x-1)(N_y-1)\) plaquette cages \(\ket{\Phi^+_{x,y}}\), the
\(2(N_x-1)+2(N_y-1)\) mirror-folded wall half-plaquettes and the \(4\) corner
traps (\(N+N_x+N_y+1\) vectors, all with \(\lambda=+1\)) span the
\(\lambda=+1\) eigenspace subject to exactly one linear relation: their
checkerboard-signed sum vanishes. The \((N_x-1)(N_y-1)\) cages
\(\ket{\Phi^-_{x,y}}\) (vertex signs \(+,-,-,+\)) together with the extended
uniform quadrupole \(\ket u\otimes\ket d\) span the \(\lambda=-1\) eigenspace.
All flat-band states except \(\ket u\otimes\ket d\) are therefore compact.
```
Also define Φ^± explicitly in main2 (main.tex has the definitions). The overview items (main2:1175–1178, main:2862–2864) should say "all but one" compact.

**I-4. main2:2272–2274 (ρ_coin of Φ⁻).** Replace with:
```latex
Because the vertex signs drop out of the reduced coin state,
\(\rho_{\mathrm{coin}}(\Phi^-)=\rho_{\mathrm{coin}}(\Phi^+)
=\tfrac12\ket s\bra s+\tfrac14\ket{h_-}\bra{h_-}+\tfrac14\ket{v_-}\bra{v_-}\),
so both carry \(S_{\mathrm{cp}}=1.5\) bits. No compact \(\lambda=-1\) state
contains \(\ket d\): within the \(\lambda=-1\) eigenspace, \(\Id\otimes\ket d\bra d\)
has rank one, with range \(\ket u\otimes\ket d\).
```

**I-5. main2:2275–2277 (resolved flat states).** Replace with:
```latex
The resolved flat states \(\ket{\psi^{(\pm1)}_{mn}}\) never contain \(\ket d\):
\(\rho_{\mathrm{coin}}=w_s\ket s\bra s+w_h\ket{h_-}\bra{h_-}+w_v\ket{v_-}\bra{v_-}\)
with, writing \(a=\cos^2\frac{k_m}{2}\), \(b=\cos^2\frac{q_n}{2}\),
\((w_s:w_h:w_v)=(2ab:(1-a)b:a(1-b))\) for \(\lambda=+1\) and
\((2(1-a)(1-b):a(1-b):(1-a)b)\) for \(\lambda=-1\). Hence
\(0<S_{\mathrm{cp}}<\log_23\approx1.585\); the supremum is approached at
\(a=b=\tfrac13\) (\(\lambda=+1\)) or \(a=b=\tfrac23\) (\(\lambda=-1\)).
```
Here "resolved" means the joint (𝓘_x, 𝓘_y) eigenbasis, and the text should say so. The 1.5-bit ceiling quoted anywhere for flat states must be replaced by log₂3.

**I-6. main2:1911–1913 (morphology panels).** Replace "mutually orthogonal" with "linearly independent eigenvectors of the same λ = +1 eigenspace; (a) and (b) are orthogonal (disjoint supports), but neither is orthogonal to (c)".

**I-7. main2:2809–2821 and 2840–2867 (IPR range in the summary boxes).** Replace the range and the "all dispersive bands" formula with:
```latex
Generic interior modes (\(m\notin\{0,N_x/2\}\), \(n\notin\{0,N_y/2\}\)) obey
Eq.~\eqref{eq:iprclosedform} and lie in \([5/(4N),9/(4N))\); axial modes
(\(m=0\), \(n\ne N_y/2\), or \(n=0\), \(m\ne N_x/2\)) obey
Eq.~\eqref{eq:ipraxial} and lie in \((1/N,3/(2N))\); the interior
\(m=N_x/2\) (or \(n=N_y/2\)) modes obey Eq.~\eqref{eq:iprnyquist} and satisfy
\(N\,\mathrm{IPR}>9/8\); the modes \((0,N_y/2)\), \((N_x/2,0)\) and
\((N_x/2,N_y/2)\) (even sides) are exactly uniform, \(N\,\mathrm{IPR}=1\).
Overall \(N\,\mathrm{IPR}\in[1,9/4)\).
```
Fix the bounds as follows:
- 5/4 is attained only when gcd > 1.
- 9/4 and the upper envelope are never attained at finite N.
- Equality 9/8 would require n = N_y/2, which is a uniform state, so the inequality is strict.

**I-8. main2:1539–1546, 1652–1656 ("every single curve").** Add the uniform family from I-7: φ = ±2π/3 for (0,N_y/2) and (N_x/2,0), and φ = ±π/2 for (N_x/2,N_y/2). It explains the point (2π/3, 1.000) in `m2_ipr_20x15_disp.dat`. Rename "Nyquist" to "quarter-wavelength (k = π/2) modes"; the Nyquist wavenumber is π.

**I-9. main2:1868–1878 and the card at 1815–1816 (degeneracies).** Replace the swap-pair explanation with:
```latex
Dispersive levels of different sectors coincide exactly whenever
\(\cos\frac{\pi m}{N_x}+\cos\frac{\pi n}{N_y}=\cos\frac{\pi m'}{N_x}+\cos\frac{\pi n'}{N_y}\).
Besides swap pairs, this happens through rational identities among cosines
(e.g.\ \(\cos\frac\pi5-\cos\frac{2\pi}5=\tfrac12\)), and it happens also on
coprime rectangles (\(4\times3\), \(6\times5\), \(9\times4\)). If both sides are
primes \(\ge7\) there are no such coincidences, since the cosines are then
linearly independent over \(\mathbb Q\). Inside a degenerate eigenspace the IPR
and the entanglement of an eigenvector depend on the basis; we quote them in the
joint \((\mathcal I_x,\mathcal I_y,U_G)\) eigenbasis, which is non-degenerate.
```
The ±π/2 statement (iff gcd > 1, exactly g−1 modes) is correct and stays. On coprime rectangles, axial points follow Eq. (ipraxial), not Eq. (iprclosedform). Also state the half-circle convention used to count zero gaps.

**I-10. main2 Fig. 2 caption (~2519–2527).** Replace "each carrying N_y modes" with "each carrying 2N_y labels (4N_y eigenstates)".

**I-11. main:682–685.** Replace with: "The walls are diagonal in h±, but bulk transport is not. The shift converts f_m h₊ into g_m h₋ together with the change of envelope (Eq. moderotation). At fixed envelope, any change of channel must come from the coin."

**I-12. main:920–926.** Replace "the most degenerate integrable walk" with "the simplest integrable walk". C = J is in the same solvable family (J̃ = diag(1,1,−1,−1)) and is even more degenerate, since U² = I. Also, "its own gauge image" holds only for D = I.

**I-13. main:1169 and the lesson box at 1235–1240.** Replace "sufficient" with:
```latex
Zero forbidden weight is necessary and sufficient for every \(P_a\in\mathscr P_{\sw}\)
to be conserved, and it is equivalent to \([C,\sigma_x]=[C,\sigma_y]=0\): in the
coherent basis \(\sigma_x=\diag(1,1,-1,1)\) and \(\sigma_y=\diag(1,1,1,-1)\),
whose joint eigenspaces are exactly \(\spanof\{h_+,v_+\}\), \(\{h_-\}\), \(\{v_-\}\).
```
In the lesson box, keep "a coin may destroy one decomposition while preserving another" but remove the SW-vs-{𝒫_x,𝒫_y} pair as an example: those two are preserved by exactly the same coins. Add the consequence: every coin commuting with both local mirrors is exactly solvable in blocks of size ≤ 4. Grover is one instance, and this should be said in main2 Ch. 2 as well.

**I-14. main:1650–1668 (Bell attribution).** Replace with: "QWProgramming's Bell coin has the four Bell states as its columns (Φ± = U ± L, Ψ± = D ± R in the order (U,D,R,L)). In our order it equals B_IIᵀ." Then add the lemma, which also explains the observed "same IPR picture":
```latex
For every coin, \((S\CC^{\mathsf T})^{\mathsf T}=(SP_0)\,U_C\,(SP_0)^{-1}\)
(using \(P_0SP_0=S^{-1}\) and \([P_0,\CC]=0\)); hence
\(\spec U_{C^{\mathsf T}}=\spec U_C\), and the eigenvectors are related by a
site permutation and complex conjugation, so their IPRs coincide.
```

**I-15. main:4370.** "~700 new dispersive levels per sector" → "≈ 357 per sector (≈ 714 in total)".

**I-16. main:4363.** "from Poisson (0.386) to COE (0.486)" → "from Poisson (0.386) to 0.486 (COE: 0.531)".

**I-17. main:4162–4172.** Replace "normally levels shift only quadratically" with "For a unitary perturbation the first-order shift is generically nonzero. Here it vanishes on the dispersive levels because 𝒫_x𝒱𝒫_x = −𝒱, while the degenerate flat bands split linearly."

**I-18. main:2174–2180 (compass Fourier).** The eigenvalue −i has total multiplicity N_x+N_y, not N_x. Correct this before any statistics of that walk.

**I-19. main:1286–1291, 1643–1648, 1695–1711.** These are exact values, not numerical upper bounds:
- L*(P) = ½, with L(DPD) = [1 + sin²(a+b)]/2;
- L*(B_I) = ¼, with retained weight cos²2a + cos²2b + cos²(a−b) ≤ 3;
- L*(B_II) = ½, with L(DB_IID) = (6 − cos²a − sin²b)/8.

Only L*(F_p) ≈ 0.07322 ≈ (2−√2)/8 remains numerical.

**I-20. main ~4760 (overlap asymptotics).** Restrict to p ≥ 1, or use the exact (1/L)[csc(π(m+p)/2L) + csc(π(m−p)/2L)].

**I-21. main2:263–266.** Unify the quasienergy sign with main.tex and CLAUDE.md: ε = −arg λ.

**I-22. main2:612–626 (the 1.50 benchmark).** Replace the last sentence with:
```latex
For a chaotic eigenstate whose four local components are independent real
Gaussians, \(N\,\mathrm{IPR}\simeq3/2\). This is the COE expectation when the
walk has a \emph{site-local} reversing antiunitary, e.g.\ \(\CC^\dagger\mathcal JK\)
for \(C=C^{\mathsf T}\), \([C,J]=0\) (which includes \(G\) and \(C_G(\theta)\)).
For a reverser that pairs distant sites, such as \(\CC^\dagger P_0K\) alone, the
local components are complex and the benchmark is \(5/4\).
```

**I-23. main2:1497–1510 ("acoustic wave equation").** Keep the identity. State that the second-order equation holds only on H_disp (dimension 2N−2), and that it becomes a leapfrog wave equation with c² = ½ only for χ_n = (−1)ⁿψ_n, i.e. near φ = π, where cos φ ≈ −1 + (k²+q²)/4.

**I-24. "Breaking one charge never produces chaos" (main2:3047, 3156, 3653; main 3619–3647).** Keep the claim. Replace the "Liouville / degree-of-freedom counting" justification with the valid proof:
```latex
If \(\mathcal I_y\) is conserved, each of its \(N_y+1\) sectors is a
one-dimensional problem in which only \(R\) and \(L\) move along \(x\); the
Bloch determinant is a Laurent polynomial of degree \(\pm1\) in \(e^{ik}\), so
each quasienergy has at most one propagating pair and each sector is a
single-channel cavity with a rigid, non-crossing ladder of levels
(\(\langle r\rangle\approx0.82\) inside one sector). The Poisson-like value
\(\approx0.39\) arises only from superposing many independent ladders.
```

**I-25. main2:2158, 2176, 2251 ("inverse duality").** Replace with "At fixed φ and for interior modes, S_cp decreases and IPR increases monotonically with |δ|". Note the exception: axial modes have both the lowest IPR and the lowest S_cp at their φ.

**I-26. main2 Ch. 2 minor items:**
- σ_x, σ_y are reflections, σ = 1 − 2P, not projectors.
- h₋ and v₋ together form the 2-dimensional E irrep of C₄ᵥ; neither is an irrep alone.
- Define V₀ and 𝒦_corner in main2.
- Rename the time index ψ_n, which clashes with the mode index n.

### 7.II — Plainly wrong or unsupportable: drop

| location | statement | why drop |
|---|---|---|
| main2 2278–2287 and Fig. 1(b) of the entanglement section | "commensurate swap mixtures reach rank 4, jumping toward 1.79 bits" | Artifact of the arbitrary basis `eig` picks inside degenerate eigenspaces; the same data break S_x < 1. Replace with the basis statement in I-9, or show only resolved-basis values. |
| main2 2263 | "exact entanglement quantization" of the cages | The cages are particular non-orthogonal vectors in huge degenerate eigenspaces. Keep the per-cage values as properties of those vectors. The basis-independent statement is S_cp ≤ log₂3 on the λ = +1 eigenspace. |
| main2 3575 (crossover figure) | θ = 0 data point "0.386 ± 0.010" | It is the Poisson constant drawn as data. Remove it, or plot the computed ℛ-resolved value (see IV-1). |
| main2 3294–3300 and main | "the lower edge of the IPR cloud is raised from 1.25 to 1.50" | False: the 5th percentile stays at ≈ 1.244. Keep only "the mean moves to ≈ 1.5". |
| main2 2921; main 3568–3576 | "gyrotropic / Coriolis deflection" | Those couplings are antisymmetric and break time reversal; C_G(θ) is symmetric and keeps A² = +1. Say "symmetric rotation h₋ ↔ v₋ by angle θ". |
| main 4406–4412 | "reaching the COE plateau proves both charges broken" | A plateau value cannot prove which symmetries are broken. The breaking is already proved directly (‖[U,𝓘_x]‖ = ½ sin θ, likewise for y). |
| main2 3640–3649; main 4387–4400 | "constructive interference of time-reversed loops locks the plateau at 0.531" | Wrong mechanism, and "locks" contradicts the data. The correct statement: A² = +1 in each ℛ sector gives a basis in which U is symmetric, so the class is β = 1 and CUE is excluded. |
| main 2233 | "relabeling of those mode sectors does not reduce this value" | Undefined and unproved. Drop, or define the relabeling group and prove it. |
| main 1050 | C → DCD as an equivalence for arbitrary diagonal D | It is an equivalence only for D of the l.1175 form, up to a global phase. Drop the general wording. |
| main 2823–2832 (lesson box) | "the map explains precisely why the Grover rotation breaks integrability" | The map shows loss of 𝒫_SW and its diagonal-gauge images, not of every integrable structure (the chapter itself says this at 2646–2649). Replace with "explains why the standing-wave reduction is lost". |
| main2 1837–1841; section title "role of the side ratio" | continuum-rectangle remarks and "side ratio" framing | The ratio is not the variable (3×2 and 21×14 have the same ratio and different spectra). Retitle "commensurability of the sides" and drop the continuum aside. |

### 7.III — True but needs a hypothesis or caveat

| location | add |
|---|---|
| main2 2244–2255; 2209–2243 | The 3/2 coin-entropy ceiling is a supremum, attained only when gcd > 1. S_min is attained only by axial modes with \|φ\| > π/2, and its cusp at ±π/2 is a log-cusp with vertical tangent. No lattice eigenstate at ±π/2 is a product state. |
| main2 1617–1648 | The 5/4 floor holds only for resolved generic modes; mixtures in degenerate spaces reach ≈ 1.02. The slope ±3 at the cusp is per radian. |
| main2 1840–1848, 2698–2705 | 31×23 and 19×13 are degenerate-free because both sides are primes ≥ 7, not because they are coprime. |
| main2 3027–3037, 3176–3180 | On commensurate rectangles, extra θ-independent exact ±1 eigenstates survive for all θ (8 of each on 6×4, 15 on 20×15). "Four special states survive / all cages melt" holds as stated only for coprime sides. The (1 − e^{−iθ}) leak holds at half the plaquette corners; the other half have (1 − e^{+iθ}). |
| main2 3030 vs eq. (TRconstruction) | Both 𝒞†𝒥K and 𝒞†P₀K reverse U_{C_G}. The first requires [C,J] = 0, which holds. Square case: τ also survives, so require N_x ≠ N_y. |
| main2 3263–3291, 3036 | Error bars: multiply std/√n by ≈ 1.3 (consecutive ratios are correlated). At θ = π/2 on odd×odd rectangles every level appears twice, mirrored about π/2, so use a quarter circle (error bar ≈ √2 larger). |
| main2 593–611 | The (0,π) window requires a commuting antiunitary pairing ε ↔ −ε inside each sector (𝒫_xK for Grover and C_G); check this per coin. |
| main2 566–574 table | Reversing antiunitary ⇒ COE only if A maps each desymmetrized sector to itself and is structured (local). Every unitary has some A² = +1 reverser. For real walks without one, the reference is β = 2. |
| main 1029–1052 | The freedom in the coherent basis is a full U(2) on {h₊,v₊} plus phases on h₋, v₋. The basis-free form 𝓛_SW = 1 − ¼Σ_k‖Π_kCΠ_k‖² makes this explicit. |
| main 739–754; main2 §1.4 | The transverse envelope is fixed by choosing that h₊, v₊ share an envelope, not by the shift. A second complete "sine–sine" family exists (block on {h₋,v₋}); it is the gauge image of 𝒫_SW at a = b = π/2, which L* detects. |
| main 4483–4493 (L*) | L* is the minimum over the diagonal-gauge orbit. For coins with connected support this is the most general diagonal gauge (4 parameters, 2 of which leave 𝓛_SW unchanged). Non-diagonal similarities are not covered. |
| main 4559–4631 (label-algebra escape) | M_q^alg = M_q(2−M_q) and L_q^route = M_q/2 hold for the full walk only for q₁, the label commuting with the shift. For q₂, q₃ the walls change the label. |
| main 2718–2720 | Replace "no universal leakage threshold exists" with "no size-independent threshold is expected or found". Support: nearby modes couple at O(1), the level spacing per sector is ∝ 1/N, so θ_c ∝ 1/N and the leakage at crossover is ∝ N⁻² [estimated]. |
| main 4926–4974 (C_rot) | The anticommuting operator plus the commuting antiunitary mirror the half circle (φ ↔ π − φ); only a quarter circle is independent. |
| main2 3380–3503; main 4014–4159 | Label the level-dynamics figure "schematic". The trajectories are formulas, not data. |
| main 4877–4906 | "900 levels" counts one conjugate branch (1800 on the full circle). |
| main 1221–1233 | The D₄ list on squares is missing the anti-diagonal reflection and the 90° rotation. |

### 7.IV — Needs new computation before any claim

| item | what to compute | why |
|---|---|---|
| IV-1. θ = 0 benchmark of the crossover (main2 3270, 3313, 3575) | Recompute θ = 0 with the same processing as θ > 0: ℛ-resolved, window (0,π), flat bands removed. The audit got 0.370 on 31×23 and 0.385 on 19×13. Alternatively, resolve 𝒫_x, 𝒫_y for all θ wherever they survive (θ = 0 only). | The 0.411 and 0.334 values mix processing conventions, so the plotted "jump" is partly an artifact. |
| IV-2. Origin of the small-θ jump (main2 3291, 3636; main 3936–3951, 4358–4373) | Split ⟨r⟩ by window: flat-band fans near 0, π vs the acoustic bulk. The audit found ≈ 0.50–0.53 in the fans and 0.451 in the bulk at θ = π/32, 31×23. | The current text attributes the jump to acoustic avoided crossings, but half the ratios come from the fans. |
| IV-3. COE plateau (main2 3640–3649; main 4387–4400) | Larger sizes and/or disorder-free ensemble averaging over sizes, with correlated-error bars. Explain the reproducible ≈ 0.507 at θ = 0.45π. | 41×29 gives ≈ 0.52, not 0.531. Until settled, say "approaches the COE value" rather than "locks". |
| IV-4. B_II "regular spectrum" (main 2246, 2298–2305) | Resolve the exact quartet structure: an invariant subspace of dimension 4(N_x−1)(N_y−1), with bulk Bloch identity U(k + (3π/2)(1,1)) = iMU(k)M, M = diag(1,−1,−1,1). Find the symmetry, desymmetrize, then compute ⟨r⟩ per sector against the β = 2 reference. | ⟨r⟩ = 0.392 on an unresolved spectrum can come from merged hidden sectors. Until then, say "Poisson-like ⟨r⟩ on an unresolved spectrum with an unexplained quartet structure". |
| IV-5. Modified Bell "chaos is not reached" (main 2512, 2605) | Repeat the symmetry search on several sizes, not only 7×5, before claiming intermediate statistics. | An intermediate ⟨r⟩ is equally consistent with unresolved sectors. |
| IV-6. Modified-Grover ⟨r⟩ table in main.tex (2371–2394) | Not recomputed by the audit. Check it uses the same window and sector conventions as main2. | Consistency with IV-1. |
| IV-7. References | Check the author list and pages of Konno–Sato–Segawa–Shikano (QSMF 2023), and the arXiv number of Higuchi–Segawa–Suzuki. | Could not be confirmed from memory. |

---

## 8. Post-application review (2026-11-29)

An external agent applied §7 following the task brief. The lead auditor then reviewed the result.

### 8.1 Checked and confirmed
- **Coverage.** `APPLIED_CORRECTIONS.md` has one entry for every item: I-1…I-26, II-1…II-11, III-1…III-17. Each names a script or derivation, the lines changed and a status. The row counts match the §7 tables (11 Drop rows, 17 caveat rows).
- **Mandatory re-verification.** The agent reports re-running every single-source script listed in the brief and reproducing the audit's numbers: `a1/cages.py`, `a2/t4_morph.py`, `a2/t2_degeneracy.py`, `a2/t1_ipr_families.py`, `a3/check_flat.py`, `a4/t4_flat.py`, `a6/lstar_analytic.py`, `a7/t3_algebra.py`, `lead/cg_flat.py`, `lead/ipr_rmt.py`.
- **Compilation.** The lead rebuilt both files independently (see Status). It is clean.
- **Spot checks of the edited text** (all correct):
  - **I-4:** ρ_coin(Φ⁻) = ρ_coin(Φ⁺) = ½|s⟩⟨s| + ¼|h₋⟩⟨h₋| + ¼|v₋⟩⟨v₋|, and Id ⊗ |d⟩⟨d| has rank one on E₋₁ with range |u⟩⊗|d⟩.
  - **I-2:** the quadrupole carries weight exactly ½ in every dispersive mode, in both files.
  - **I-15:** "≈ 357 per sector (≈ 714 in total)". **I-16:** "to 0.486 (COE: 0.531)".
  - **II-3:** the θ = 0 point (0.386 ± 0.010) is removed from `fig:r_crossover`.
  - **III-4:** corner leaks ∝ (1−e^{−iθ}) at two opposite corners and ∝ (1−e^{+iθ}) at the other two; complete melting only on coprime rectangles; θ-independent ±1 states survive when gcd > 1.
  - **I-22:** the 5/4 benchmark for the non-local reverser 𝒞†P₀K versus 3/2 for a site-local one.
- **Details the agent made explicit**, both consistent with the audit:
  - (i) the sign of the gauge-parameter matching between `eq:Lstar` and `eq:gauge`;
  - (ii) at p = 0, |⟨f₀,g_m⟩| = (√2/L) csc(πm/2L).
- **Macro.** Neither file defined `\clnote`. The agent added `\newcommand{\clnote}[1]{{\color{red!70!black}\footnotesize[\textbf{CL:} #1]}}` to both preambles. It needs `xcolor`, which both files already load.
- **Untouched paths.** Per the agent, no file in `QWProgramming/`, `JA_libs`, `Miguel_notes/scripts/` or `Miguel_notes/Figures/` was modified.

### 8.2 Deviations from the brief
1. **No branch.** The edits were made directly on `main`, uncommitted. `main.tex` and `main2.tex` already had uncommitted changes before the audit. `git diff HEAD` therefore mixes the author's earlier edits with the agent's, and no stash or backup separates them. The committed `main.pdf` and `main2.pdf` were also rebuilt.
2. **Out-of-scope content.** The agent added a new chapter to `main2.tex` (see 8.3). Its log says the user asked for this after the audit pass.
3. **Log bookkeeping.** The 7.III table of the log has a placeholder row before "III-17". No item is missing.

### 8.3 New, unaudited material
- **`main2.tex`, Chapter 3:** *Exact Integrability Beyond the Standard Grover Coin: Mirror-Symmetric and Gauge-Twisted Families*, lines 2991–4153 (about 1160 lines). It was inserted before *Integrability Breaking*, which is now Chapter 4. The reading guide now says "four-chapter notes".
- **None of its claims has been verified.** Until it is audited, treat it as a draft. In particular:
  - check it against §2 finding 1, which says 𝓛_SW = 0 ⇔ [C,σ_x] = [C,σ_y] = 0, so solvability belongs to the whole mirror-symmetric class;
  - check its gauge statements against II-9 and III-11 (only the two-phase diagonal gauge, and only the diagonal orbit is covered).
- The review is deferred by the author.

### 8.4 Still open
1. Audit the new Chapter 3 of `main2.tex` (8.3).
2. Do the new computations of tier 7.IV (IV-1 … IV-7). The `\clnote` markers in both files show where each result is needed.
3. Optionally, check the agent's logged line numbers against the current files. The spot checks in 8.1 all landed where the log says.

---

# Appendices: full step-by-step audit by block

- **A.** main2 Ch. 1 (foundations, 16-cell map, Grover introduction), by the lead auditor.
- **B.** main.tex Ch. 1–4 (reading guide; Floquet, shift, rectangle, 16-cell map) and the main2 wall-mask figure.
- **C.** main.tex coin chapter and "complete walk, coin by coin".
- **D.** Exact integrability of the Grover walk (main2 1145–1536; main 2835–3517).
- **E.** IPR anatomy and side ratio (main2 1536–2122).
- **F.** Entanglement entropy and the 31×23 DOS (main2 2122–2874).
- **G.** Integrability breaking by C_G(θ) (main2 2874–3706; main 3517–4437).
- **H.** Routes out of solvability, gauge appendix, advanced diagnostics, supplementary records, legacy shift, references (main 2639–2835, 4437–5524).

Note on script paths inside the appendices: they refer to `scratchpad/audit/<block>/`. The same files are in `Miguel_notes/audit/scripts/<block>/`, with the mapping lead → A, a5 → B, a6 → C, a1 → D, a2 → E, a3 → F, a4 → G, a7 → H.



---

# Appendix A

## Lead audit: main2.tex Chapter 1 (lines 94–1145)

Scripts: `scratchpad/audit/lead/ch1_checks.py`, `ipr_coe.py`, `ipr_rmt.py`.
Numerical checks were run on 4×3, 5×5, 6×4, 7×5 (and 19×13 for the IPR benchmark), with 1-based sites, order (R,L,U,D), U = S(I⊗C), stay-and-reverse walls.

| id | location | claim | verdict |
|---|---|---|---|
| L1 | main2:299–341 | S is a real permutation, S⁻¹ = Sᵀ | CORRECT |
| L2 | main2:332–338 | Wall timing; corners need no extra rule | CORRECT |
| L3 | main2:345–355 | 𝒥S𝒥 = S⁻¹ | CORRECT |
| L4 | main2:360–366 | Bulk Bloch matrix Λ(k)C | CORRECT WITH CAVEAT (sign convention) |
| L5 | main2:375–384 | Row/column decomposition, dimension count | CORRECT |
| L6 | main2:385–399 | Spectrum of S, minimal period 2·lcm | CORRECT |
| L7 | main2:497–509 | Product identity and the shift bridge | CORRECT |
| L8 | main2:510–516 | "coarse symmetries" vs "complete reductions" | CORRECT (definition), see L8 note |
| L9 | main2:521–557 | [S,𝒫ₓ]=[S,𝒫_y]=[S,ℛ]=0, D₂, Tr ℛ = 0, coin criterion | CORRECT WITH CAVEAT |
| L10 | main2:566–574 | Table of symmetry types | CORRECT WITH CAVEAT |
| L11 | main2:576–588 | A = 𝒞†P₀K, AUA⁻¹ = U⁻¹, A² = +1 | CORRECT |
| L12 | main2:593–611 | ⟨r⟩ definition and benchmarks | CORRECT WITH CAVEAT |
| L13 | main2:612–626 | IPR bounds; N·IPR ≃ 1.50 for a "COE chaotic eigenstate" | CORRECT WITH CAVEAT (basis-dependent; see below) |
| L14 | main2:765–790 | Coherent basis, Q, C̃ = Q†CQ | CORRECT |
| L15 | main2:792–826 | Half-site cosine/sine bases; S-rotation by k_m | CORRECT |
| L16 | main2:827–846 | Sectors 𝒦_mn, terminal singletons, completeness, [S,P_a]=0 | CORRECT |
| L17 | main2:848–871 | 16-cell rule, leakage identity, the "iff" | CORRECT |
| L18 | main2:873–891 | Two-phase gauge similarity, L* | CORRECT |
| L19 | main2:894–912 | M_split, M_q ranges | CORRECT |
| L20 | main2:918–960 | Grover properties, G̃ = σₓ⊕(−1)⊕(−1), L = L* = 0 | CORRECT |
| L21 | main2 Fig. 1, 3 captions | Figure statements | CORRECT |

## L1–L3. Shift
*Permutation.* Every basis ket |r,d⟩ has exactly one image. Injectivity: interior images |r+δ_d,d⟩ keep the label d, so two interior images can only coincide if they come from the same (r,d). A wall image |r, d̄⟩ (with r+δ_d ∉ Ω) cannot coincide with an interior image |r'+δ_{d̄}, d̄⟩ = |r,d̄⟩: that would require r' = r − δ_{d̄} = r + δ_d ∉ Ω. So S is injective on a finite set, hence a permutation, real and orthogonal: S⁻¹ = Sᵀ = S†. ✔

*Reversal.* Interior: 𝒥S𝒥|r,d⟩ = 𝒥S|r,d̄⟩ = 𝒥|r+δ_{d̄}, d̄⟩ = |r−δ_d, d⟩ = S⁻¹|r,d⟩, because S|r−δ_d,d⟩ = |r,d⟩ whenever r−δ_d ∈ Ω. Wall, case r−δ_d ∉ Ω: then 𝒥S𝒥|r,d⟩ = 𝒥S|r,d̄⟩ = 𝒥|r,d⟩ = |r,d̄⟩, and S|r,d̄⟩ = |r,d⟩ because r+δ_{d̄} = r−δ_d ∉ Ω. So it equals S⁻¹|r,d⟩. ✔ (numerically exact on all sizes tested). The statement that this is a *reversing* relation and not a commutation is correct.

## L4. Bloch matrix
For ψ(x,y) = e^{i(k_x x + k_y y)} χ, interior transport gives (Sψ)_R(x) = ψ_R(x−1) = e^{−ik_x}ψ_R(x), so the R component picks up e^{−ik_x}. Λ = diag(e^{−ik_x}, e^{ik_x}, e^{−ik_y}, e^{ik_y}) is correct for this sign convention. ✔ *Caveat:* with this convention, a positive group velocity in R corresponds to quasienergy ∝ −k. That is harmless, but it is the opposite of the common e^{+ik} convention. Keep it consistent with later dispersion formulas.

## L5–L6. Rows, columns and the spectrum of S
The row space ℋ_y^H (fixed y, labels R,L) is S-invariant because R/L moves and the R↔L wall flips keep y. Dimension count: N_y·2N_x + N_x·2N_y = 4N. ✔
On a row, S acts as the single cycle |1,R⟩→…→|N_x,R⟩→|N_x,L⟩→…→|1,L⟩→|1,R⟩ of length 2N_x. The spectrum of a cyclic permutation of length ℓ is the ℓ-th roots of unity e^{2πik/ℓ} = e^{iπk/N_x}, k = 0..2N_x−1, each simple. With N_y identical rows, each root has multiplicity N_y. Columns work the same way. ✔
Period: S^p = I iff 2N_x | p and 2N_y | p, i.e. p is a multiple of lcm(2N_x, 2N_y) = 2·lcm(N_x,N_y). ✔ (Checked numerically: no smaller period.) The figure values for 8×5 (period 80; 16 roots ×5, 10 roots ×8) are correct.
*Remark (not an error):* on the union, ±1 have multiplicity N_x+N_y (both families contain them), and further coincidences e^{iπk/N_x} = e^{iπk'/N_y} occur, with gcd-dependent multiplicity. The multiset statement in Eq. (identityspectrum) is still correct.

## L7. Product identity and bridge
[SC,Q] = SCQ − QSC = S(CQ − QC) + (SQ − QS)C. ✔ If [S,Q] = 0, then [U,Q] = S[𝒞,Q] and S is invertible, so [U,Q] = 0 ⇔ [𝒞,Q] = 0. ✔

## L8. Coarse versus complete
This is a definition and it is consistent. *Note on physical content:* any finite unitary has D commuting rank-1 spectral projectors, so "complete integrable reduction" only means something because the sectors are built from the geometry before diagonalization and have dimension O(1). The text says this ("constructed prior to diagonalizing U"), which is the right criterion. It is worth stating explicitly that this is the operational definition of "integrable" used throughout.

## L9. Reflections
Explicit check of 𝒫ₓS𝒫ₓ = S, interior R: 𝒫ₓ|x,y,R⟩ = |N_x+1−x, y, L⟩ → S (if x<N_x) → |N_x−x, y, L⟩ → 𝒫ₓ → |x+1, y, R⟩ = S|x,y,R⟩. Wall x = N_x: |1,y,L⟩ → S → |1,y,R⟩ → 𝒫ₓ → |N_x,y,L⟩ = S|N_x,y,R⟩. The other labels work the same way. Also ℛ = 𝒫ₓ𝒫_y = P₀𝒥. Tr ℛ = 0 because d̄ ≠ d for every label, so no basis ket is fixed, even at the centre site of an odd×odd rectangle. Hence Π_± = ½(I ± ℛ) have rank 2N each. ✔ (all numerically exact)
*Coin criterion:* 𝒫ₓ = X⊗σₓ with X the position mirror, so [𝒞,𝒫ₓ] = X⊗[C,σₓ], which vanishes iff [C,σₓ] = 0. ✔
*Caveats.* (i) "For N_x ≠ N_y they form D₂": they also form a D₂ subgroup when N_x = N_y. Squareness adds the diagonal reflection and makes the group D₄; it does not remove D₂. (ii) The joint projectors Π_{p_x p_y} are only conserved when the coin satisfies both conditions.

## L10. Symmetry-type table
Commuting antiunitary A (AUA⁻¹ = U): from Uψ = λψ we get U(Aψ) = A(λψ) = λ̄(Aψ). So spectra pair λ ↔ λ̄ — *within a sector only if A preserves that sector*. ✔ with that caveat.
Reversing antiunitary with A² = +1 → COE: this is the standard Dyson/Haake criterion. It needs to hold within each fully desymmetrized sector, with no additional unitary symmetry, and with A mapping the sector to itself (if A exchanges two sectors, each one is CUE-like). The table's wording ("inside a chaotic sector") is acceptable, but it should state the sector-preservation condition.
Spectral rotation VUV† = e^{iα}U: correct.

## L11. Time reversal for symmetric coins
P₀ = ℛ𝒥 acts only on position, so [P₀,𝒞] = 0, P₀² = I, and P₀SP₀ = ℛ𝒥S𝒥ℛ = ℛS⁻¹ℛ = S⁻¹ (using [ℛ,S] = 0 and [ℛ,𝒥] = 0). With S real and C = Cᵀ (so C̄ = C†):
A U A⁻¹ = 𝒞†P₀ (S𝒞̄) P₀𝒞 = 𝒞† S⁻¹ 𝒞̄ 𝒞 = 𝒞† S⁻¹ 𝒞†𝒞 = (S𝒞)⁻¹. ✔
A² = 𝒞†P₀ K 𝒞†P₀ K = 𝒞† 𝒞̄† = 𝒞†𝒞 = I (since 𝒞̄† = (𝒞†)̄ = 𝒞 for symmetric C). ✔ Numerically exact with random symmetric unitary coins.

## L12. Spacing ratio
Definitions and benchmarks match Atas et al. (2013): Poisson 2 ln 2 − 1 = 0.38629, GOE 0.5307, GUE 0.5996. COE/CUE share the large-N values. ✔
*Caveat:* restricting to the window (0, π) is only justified when a commuting antiunitary (conjugate pairing λ ↔ λ̄) acts within the sector, e.g. when U is real (Grover). For a non-real U (such as C_G(θ)) there is no a priori reason for pairing, and the full circle should be used unless pairing is verified. Including a pair-mirrored spectrum in a single ⟨r⟩ creates spurious degeneracy-like correlations near 0 and π. Removing the flat bands is necessary because exact degeneracies give r = 0.

## L13. IPR and the 1.50 benchmark
Bounds: Σ_r P(r) = 1. Cauchy–Schwarz gives Σ P² ≥ 1/N, and Σ P² ≤ (Σ P)² = 1. ✔
*1.50:* if the 4N components are i.i.d. real Gaussian with variance 1/(4N), then P(r) = (1/4N)χ²₄, E[P²] = (1/16N²)(Var + mean²) = (8+16)/(16N²), so N·IPR = N²·E[P²] = 3/2. ✔ If the components are complex Gaussian (four complex components per site), P = (1/8N)χ²₈ and N·IPR = (16+64)/64 = 5/4.
**Caveat (physically relevant).** "COE" means the eigenvectors are real *in the basis fixed by the antiunitary*, not necessarily in the site⊗direction basis. For the generic reversal the text constructs, A = 𝒞†P₀K, the antiunitary is non-local: it pairs site r with r̄ through φ(r) = C†φ̄(r̄). Each φ(r) is then a free *complex* 4-vector, so the Gaussian benchmark is N·IPR = 5/4. I checked this directly: random A-real COE vectors on 19×13 give 1.2497, against 1.5002 for K-real vectors (`ipr_rmt.py`). The value 3/2 is right only if a *site-local* reversal exists. For coins with C = Cᵀ **and** [C,J] = 0 one does: A' = 𝒞†𝒥K, which satisfies A'UA'⁻¹ = U⁻¹ and A'² = C†JCJ = I. This covers G and C_G(θ), so 1.50 is the right benchmark for the Grover family. The text should say that the benchmark depends on which antiunitary is present.

## L14–L16. Coherent basis and standing-wave sectors
The columns of Q are h₊,v₊,h₋,v₋ in (R,L,U,D) coordinates, and Q is real orthogonal. ✔
*Orthonormality.* f_m^{(L)}, m = 0..L−1, is the DCT-II basis and g_m, m = 1..L, is the DST-II basis, both orthonormal with the stated normalizations. ✔
*Rotation.* For ψ_R = ψ_L = f/√2: (Sψ)_R(x) = f(x−1)/√2 and (Sψ)_L(x) = f(x+1)/√2 for all x, using the even half-site extension f(0) = f(1), f(N+1) = f(N), which is exactly the wall rule. With f(x±1) = cos k f(x) ∓ (sin k) s(x), s(x) = sin[k(x−½)]·norm, we get S|f;h₊⟩ = cos k|f;h₊⟩ + sin k|g;h₋⟩. For 0<m<N_x the normalizations of f_m and g_m coincide. The second line follows by orthogonality. The terminal cases (f₀: eigenvalue +1; g_{N_x}: s(x) = (−1)^{x+1}, odd extension, eigenvalue −1) are ✔.
*Completeness.* Σ_{mn} r_mn = 2N + (N_x−1)N_y + N_x(N_y−1) = 4N − N_x − N_y, plus N_x + N_y singletons = 4N. ✔ Numerically the full basis is orthonormal, and every P_a commutes with S (exact to machine precision).

## L17. 16-cell rule and leakage identity
Derivation: [U,P_a] = S[𝒞,P_a], so ‖[U,P_a]‖²_F = ‖[𝒞,P_a]‖²_F = 2 Tr P_a − 2 Tr(P_a𝒞†P_a𝒞). Hence
𝓛 = (1/2D) Σ_a ‖·‖² = 1 − (1/D) Σ_a Tr(P_a𝒞†P_a𝒞) = average one-step escape probability. ✔
Inside 𝒦_mn, ⟨a_mn|𝒞|c_mn⟩ = C̃₁₃⟨f_m|g_m⟩ = 0, because ⟨f_m|g_m⟩ = (1/L)Σ_j sin[2πm(j−½)/L] = 0 for 0<m<L. Likewise ⟨f_m g_n|g_m f_n⟩ = 0, so forbidden cells contribute nothing to the retained weight. Summing over sectors and singletons gives
Σ_a Tr(P_a𝒞†P_a𝒞) = N(Σ_{a,b≤2}|C̃_ab|² + |C̃₃₃|² + |C̃₄₄|²),
which gives Eq. (Lswcells). ✔ (numerical match to 1e-15 with random CUE coins). The "iff" holds because 𝓛 is a sum of non-negative terms. 𝓛 = 0 ⇔ all forbidden C̃_ij = 0 ⇔ C̃ = C₊⊕e^{iα}⊕e^{iβ} (unitarity forces the 1×1 blocks to be phases). ✔
*Scope caveat:* 𝓛_SW = 0 is the condition for *this particular* family 𝒫_SW. 𝓛_SW > 0 does not rule out other exact reductions (the text acknowledges this elsewhere through the gauge freedom, and main.tex ch. 9 discusses it).

## L18. Gauge
Direct computation: W S W† multiplies every transition out of label R by e^{iα} and every transition out of L by e^{−iα}. This holds for interior moves (from e^{iαx}) and for wall flips (from D_LL/D_RR = e^{iα} at x = N_x; D_RR/D_LL at x = 1 together with the absence of a position change gives e^{−iα} for L input). So WSW† = S(I⊗D̄²), and WUW† = S D̄² D C D† = S(I⊗D̄CD̄). ✔ (numerically exact). L* as a minimum over this two-parameter family is well defined. *Caveat:* it is a minimum over *this* gauge family only, not over all similarity transformations that preserve the form S(I⊗C') (see report a7 for the general question).

## L19–L20. Mixing measures and Grover
‖[C,q]‖² + ‖{C,q}‖² = Σ_ij|C_ij|²[(q_i−q_j)² + (q_i+q_j)²] = 4Σ|C_ij|² = 16, so the minimum is ≤ 8 and 𝓜_q ∈ [0,1]. ✔ M_split ∈ [0,1]: each column of a unitary is a unit vector, so {|C_{d'd}|²}_{d'} is a probability vector with Shannon entropy in [0, ln 4]. Summing over the 4 columns gives a total in [0, 4 ln 4]. The maximum is reached iff all |C_ij|² = ¼ (complex Hadamard), and the minimum iff C is a monomial (phase-permutation) matrix. ✔
G: G² = 4|s⟩⟨s|s⟩⟨s| − 4|s⟩⟨s| + I = I. ✔ Real symmetric. ✔ |G_ij| = ½ → M_split = 1. For each q_α, 8 entries lie in-block and 8 off-block, each of weight ¼ and multiplied by 4, so both norms equal 8 → M_q = 1. ✔ Since |s⟩ = (|h₊⟩+|v₊⟩)/√2, we get G̃ = [[0,1],[1,0]] ⊕ (−1) ⊕ (−1). ✔ Then 𝓛 = 0, and L* = 0 because L* ≤ L and L* ≥ 0. ✔

## L21. Figures
Fig. 1(c): S^t|f_m;h₊⟩ = cos(tk_m)|f;h₊⟩ + sin(tk_m)|g;h₋⟩ with k = π·2/8 = π/4 gives weights cos²(πt/4) and sin²(πt/4), as plotted. ✔ Fig. 3 caption (G̃ entries) ✔.

## Also verified numerically
The Grover walk is exactly block-diagonal in 𝒫_SW (off-block residual ≤ 2e-15), and the union of block spectra equals the full spectrum (4×3, 5×5, 6×4, 7×5).


---

# Appendix B

## A5 — main.tex 79–1266 (reading guide, Ch. 1–4) + main2.tex 629–763 (wall-mask figure)

Scripts: scratchpad/audit/a5/ (walk.py, checks.py, checks2.py, checks3.py and their *_out.txt).
Independent numpy implementation. Sizes: 1×3, 2×2, 3×2, 4×4, 5×3, 5×5, 6×4, 6×9, 7×5, 8×6, 12×9.

## Conventions
- Ω = {1..N_x}×{1..N_y}, order (R,L,U,D), U = S(I⊗C), stay-and-reverse with amplitude +1. Q, f_m and g_m are identical to main2.
- **Quasienergy sign differs between the files.** main.tex 197–203 defines ε = −φ/T, which matches CLAUDE.md. main2.tex 263–266 calls φ itself the quasienergy. Spacing statistics are unaffected, but any signed quasienergy statement or plot label is affected.
- The project code (QWMisc) uses order {U,D,R,L} and sites 0..a. The notes use (R,L,U,D) and 1..N.

## Summary table
| id | main.tex lines | claim | verdict |
|---|---|---|---|
| A5-01 | 114–119 | convention | CORRECT (same as main2) |
| A5-02 | 79–112 | stage table | CORRECT WITH CAVEAT (stages 8–9 use loaded terms) |
| A5-03 | 196–205 | ε = −φ/T | CORRECT; sign inconsistent with main2 |
| A5-04 | 145–190 | dim 4N, coin action, step, SC ≠ CS | CORRECT |
| A5-05 | 207–219 | consequences of unitarity | CORRECT |
| A5-06 | 221–252 | conserved Q/P; sufficient-not-necessary; eigenprojectors trivial | CORRECT |
| A5-07/08 | 297–338 | shift; permutation via unique predecessor | CORRECT |
| A5-09 | 340–346 | axis preserved | CORRECT |
| A5-10 | 350–373 | JSJ = S⁻¹; (JK)² = 1 | CORRECT |
| A5-11 | 393–407 | edge rules | CORRECT |
| A5-12 | 409–448 | rows/columns invariant, single cycles of length 2N_x, 2N_y | CORRECT |
| A5-13 | 473–484 | Fourier vectors; order 2·lcm (minimal) | CORRECT |
| A5-14 | 486–504 | direct sum vs tensor product | CORRECT WITH CAVEAT (last sentence vague) |
| A5-15/16/17 | 506–566 | reflections commute with S; D₂; Tr R = 0; D₄ on square; four reversers; RJ keeps d | CORRECT |
| A5-18 | 568–582 | no translation symmetry; Λ(k)C | CORRECT WITH CAVEAT (plane-wave sign convention unstated) |
| A5-19 | 682–685 | "any ± mixing in the full walk must come from the coin" | INCORRECT |
| A5-20 | 687–715 | envelopes | CORRECT WITH CAVEAT (shift does not preserve product form) |
| A5-21 | 717–737 | mirror continuation | CORRECT |
| A5-22 | 739–754 | transverse factor "fixed by shift invariance"; only h₊,v₊ share an envelope | MISLEADING |
| A5-23 | 756–793 | f,g orthonormal; mode rotation; endpoints | CORRECT |
| A5-24 | 795–852 | sectors, r_mn, completeness, [S,P_a] = 0, minimality | CORRECT |
| A5-25 | 854–904 | identity-coin spectrum, periods | CORRECT |
| A5-26 | 906–918 | running wave uniform in x | CORRECT |
| A5-27 | 920–926 | identity coin is "the most degenerate integrable walk" | INCORRECT |
| A5-28 | 928–961 | fig12/fig13 captions | CORRECT |
| A5-29 | 963–996 | the square decides compatibility | CORRECT (necessity true but not proved in the text) |
| A5-30 | 998–1013 | any orthonormal basis; column probabilities | CORRECT |
| A5-31 | 1029–1052 | only the coherent basis; free choices are order and phases | CORRECT WITH CAVEAT (overstated) |
| A5-32 | 1054–1067 | Q; Grover squares | CORRECT |
| A5-33 | 1085–1113 | allowed iff E_i = E_j; 6 allowed / 10 forbidden | CORRECT |
| A5-34 | 1115–1132 | L_SW formula and interpretation | CORRECT WITH CAVEAT |
| A5-35 | 1134–1141, 1169 | L_SW = 0 ⇒ sectors invariant ("sufficient") | CORRECT, but it is also necessary, and ⇔ [C,σ_x] = [C,σ_y] = 0 (not stated) |
| A5-36 | 1142–1164 | block U_mn, singletons, Grover case | CORRECT |
| A5-37 | 1166–1186 | gauge, routing, independent axes | CORRECT WITH CAVEAT |
| A5-38 | 1187–1204 | F_c: L = 1/2, L* = 0; P: L = L* = 1/2 | CORRECT |
| A5-39 | 1206–1233 | [U,G] = S[C,G]; table | CORRECT WITH CAVEAT (D₄ list incomplete) |
| A5-40 | 1235–1264 | SW sectors and parity are "different labels" | MISLEADING by omission for SW vs {P_x,P_y} |
| A5-41 | main2 629–763 | TikZ wall-mask figure | CORRECT |

## Details

### A5-35 / A5-40 — the key structural equivalence (most important)
In the coherent basis σ_x = diag(1,1,−1,1) and σ_y = diag(1,1,1,−1). Their joint eigenspaces are span{h₊,v₊} for (+,+), {h₋} for (−,+) and {v₋} for (+,−). A 4×4 matrix commutes with both iff it is block-diagonal on these three spaces, i.e. iff C̃ = C₊⊕e^{iα}⊕e^{iβ}. This is exactly the zero-forbidden-weight condition. So

  **L_SW(C) = 0 ⇔ [C,σ_x] = [C,σ_y] = 0 ⇔ 𝒫_x and 𝒫_y are both symmetries of the full walk.**

The lead auditor re-derived this by hand. Consequences:
- L_SW equals the coin's asymmetry under the local D₂: L_SW = 1 − ¼Σ_k‖Π_k C Π_k‖²_F over the three joint eigenprojectors (checks3, to 1e−15).
- The 16-cell test is necessary and sufficient. Necessity: invariance of even one generic 𝒦_mn already forces every forbidden cell to vanish (near-block test coin: leak 0.07; Grover: 1e−15). The text claims only "sufficient" (line 1169).
- It is the same condition as rows 1–2 of the symmetry table (1221–1222). It therefore contradicts the lesson box (1235–1240), which presents SW sectors and the parities 𝒫_x, 𝒫_y as independent labels.
- Every homogeneous coin that respects both mirror reflections is exactly solvable in blocks of dimension ≤ 4. Grover is one instance.
- Gauged version: L* = 0 ⇔ some gauge image DCD commutes with σ_x and σ_y.

### A5-22 — the shift does not fix the transverse factor
span{f_m(x)G(y)h₊, g_m(x)G(y)h₋} is shift-invariant for any G(y) (checked with random G). The transverse factor is fixed only by the choice to let h₊ and v₊ share an envelope.

The opposite choice gives a second complete, S-invariant "sine–sine" family 𝒫'_SW:
- sectors {g_m g_n h₋, g_m g_n v₋, f_m g_n h₊ (m < N_x), g_m f_n v₊ (n < N_y)};
- singletons f₀g_n h₊ and g_m f₀ v₊;
- mask: a block on {h₋,v₋} and diagonal on h₊, v₊.

Examples: Q(1⊕1⊕σ_x)Qᵀ and ZGZ with Z = diag(1,−1,1,−1). Both have L_SW = 1/2 and L* = 0, and they leak ~1e−15 from 𝒫'_SW, i.e. they are exactly solvable. In fact D_{π/2,π/2} G D = −ZGZ, and the staggered phase (−1)^j maps f_m ∝ g_{L−m}, so 𝒫'_SW is the gauge image of 𝒫_SW. L* catches this case. The fixed mask, however, applies to 𝒫_SW only.

### A5-19 — wrong claim about ± mixing
Walls are diagonal in h±, bulk transport is not. A localized h₊ at x becomes (|x+1,R⟩+|x−1,L⟩)/√2, which has weight ½ in h₋. Eq. (moderotation) itself says S maps f_m h₊ to cos k f_m h₊ + sin k g_m h₋.
Fix: "at fixed envelope, any change of channel must come from the coin; the shift converts f_m h₊ ↔ g_m h₋ together with the envelope."

### A5-27 — identity is not the most degenerate integrable walk
C = J is in the solvable family (J̃ = diag(1,1,−1,−1)). U|x,R⟩ = |x−1,L⟩ and U|x−1,L⟩ = |x,R⟩, so U² = I and the spectrum is {±1}. The largest multiplicity is 82/140 on 7×5 and 110/192 on 8×6, against 12 and 14 for C = I. Also, "its own gauge image" holds only for D = I, since DID = D².

### A5-31 — basis freedom
Bases of the form Q(W⊕e^{iφ₁}⊕e^{iφ₂}) with W ∈ U(2) also assign each vector a single envelope; for example (h₊+v₊)/√2 = (1,1,1,1)/2. So the freedom is a full U(2) on {h₊,v₊}, not just ordering and phases.
- Basis-free form: L_SW = 1 − ¼Σ_k‖Π_kCΠ_k‖², with Π₊ = (I+J)/2, Π_{h−} = P_H(I−J)/2, Π_{v−} = P_V(I−J)/2.
- Invariant (to 1e−15) under C → W₁CW₂ with block-diagonal W's; under conjugation by σ_x, σ_y, J, τ and the 90° rotation; and under transpose, complex conjugation and adjoint.
- Not gauge invariant: 0.479 becomes 0.526 at a = 0.4, b = 1.1.

### A5-34 — what L_SW measures
(1/D)Σ_a‖(1−P_a)UP_a‖²_F = L_SW, verified. This is a one-step average over a sector basis, not a long-time escape rate.

### A5-15–17 — reflection extras
These facts are not in the text but are useful:
- Tr 𝒫_x = 2N_y if N_x is odd and 0 if N_x is even.
- Hence rank Π_{p_x p_y} = N_xN_y + (p_x N_y [N_x odd] + p_y N_x [N_y odd])/2.
- On squares, τ and the 90° rotation also commute with S (D₄); the table at 1221–1233 omits the anti-diagonal reflection and the rotation.

### A5-36 / A5-37 / A5-38 — numbers
- Union of block spectra vs full spectrum: mismatch ≤ 7e−15 for all sizes, for random block coins and for Grover. The text quotes 4.6e−15 and 7.8e−15.
- Gauge: W = e^{2i(ax+by)}⊗I gives WSW† = DSD. The walls require α_R+α_L ∈ {0,π}, and the π branch reduces to the same family.
- Routing coin P on 5×3 has cycles [2,2,6,6,10,10,12,12]. Axis-block coins reduce to repeated 1D walks.
- F_c: L = 0.5, L* = 0, and DF_cD = (iσ_x)⊕(−1)⊕(i). P: L = L* = 0.5, even when minimizing over arbitrary diagonal D (20000 samples).

### A5-41 — main2 wall-mask figure
- (a) Arrows and arcs are correct.
- (b) Plotted values f = (.5, 0, −.5, −.5, 0, .5) and g = (.2887, .5774, .2887, −.2887, −.5774, −.2887); mirror points f(0) = f(7) = .5, g(0) = −.2887, g(7) = +.2887. All correct.
- (c) 6 allowed / 10 forbidden cells, labels and axes match.

## Most important problems (ranked)
1. **A5-35/A5-40:** mask condition ⇔ mirror symmetry under 𝒫_x and 𝒫_y; it is "iff", not just "sufficient". The lesson box contradicts this for that pair.
2. **A5-22:** the shift does not fix the transverse factor. A second, gauge-related standing-wave family exists, so the mask is specific to 𝒫_SW.
3. **A5-19:** the claim about ± mixing is incorrect.
4. **A5-27:** "most degenerate" is incorrect; C = J gives U² = I.
5. **A5-03:** opposite quasienergy signs in main and main2.
6. **A5-31:** basis claim overstated.
7. **Minor:** A5-18, A5-34, A5-14, A5-39, A5-37.


---

# Appendix C

## A6 — Coin chapter and "complete rectangular walk, coin by coin" (main.tex 1266–2639)

Scripts are in scratchpad/audit/a6/: walk.py, local_coins.py, lstar_analytic.py, fp_fit.py, full_walk.py, full_walk2.py, bell2.py, bell_misc.py, bonus.py, quartet_struct.py, grover_r.py, big.py, plus their *.out files.

Conventions are the same as main2: L* is a minimum over D = diag(e^{ia},e^{−ia},e^{ib},e^{−ib}), with period π in a and b. QWProgramming uses the coin order (U,D,R,L), which matters for B_II.

**Overall.** Almost everything checks out, analytically and numerically. That includes every explicit 4×4 matrix (unitarity, coherent transforms, entries); all M_split, M_q, L_route and L_SW values; the compass Fourier gauge with an explicit W; Grover's blocks, counts and the full 40×35 sector table; the B_I leakage formulas; every modified-Grover symmetry, including V₀ and its commutation sign; the modified-Bell coherent square; and the B_II 40×35 numbers (5304 quartet levels, ⟨r⟩ = 0.392, 14 zero gaps) and corner states.

| id | lines | claim | verdict |
|---|---|---|---|
| C1 | 1271–80 | display conventions | CORRECT |
| C2 | 1286–91 | L* listed as numerical upper bound for P, F_p, B_I, B_II | CAVEAT: exact for P, B_I, B_II |
| C4–C9 | 1311–1446 | M_split range; L_route; M_q = 2 min(p,1−p); 24 permutations vs 3 splits; M_axis = h₂(M_q1/2) | CORRECT (L_route range [0, 3/4] not stated) |
| C10–C12 | 1448–1524 | identity, permutation P, Grover | CORRECT |
| C13 | 1529–61 | Fourier F_c, F_p (eigenvalues 1,1,−1,i; F⁴ = I) | CORRECT |
| C14 | 1563–86 | F_c coherent action, D = diag(i,−i,1,1), L* = 0 | CORRECT (relative v₋ factor is −i, not i) |
| C15 | 1587–96 | F_p: L_SW = 9/16, L* ≤ 0.073 | CAVEAT: numerical minimum 0.0732233 = (2−√2)/8 to 1e−16 (not proven) |
| C16–C17 | 1605–48 | B_I properties; L* ≤ 1/4 | CORRECT; L* = 1/4 exactly |
| C18 | 1650–68 | "rows of QWProgramming's Bell coin are the Bell states → B_II" | INCORRECT (the code's coin is B_IIᵀ; spectrally harmless) |
| C19–C20 | 1669–1711 | B_II eigenphases ±π/12, ±7π/12; order 24; L_SW = 5/8; L* ≤ 1/2; B_IIᵀ gives same IPR | CORRECT (L* exact; isospectrality proven below) |
| C21–C26 | 1716–1828 | C_G(θ); C_*; B_II(θ); L_SW(B_II(θ)) = 5/8 constant | CORRECT. C25 caveat: L* does vary, 0.5 → 0.444 |
| C27–C28 | 1839–98 | compatibility test; benchmarks | CORRECT |
| C29 | 1900–16 | time reversal vs conjugate pairing | CAVEAT: needs a *structured* reverser; the β = 2 reference for real walks without one is missing |
| C30–C33 | 1918–2006 | A = C†P₀K; relation table; leakage identities | CORRECT |
| C34 | 2008–33 | permutation-walk cycle solution | CORRECT (cycle structure added below) |
| C35–C41 | 2035–2157 | Grover blocks, counts, parities, 40×35 table, pooled means 0.3895/0.3733, van Hove peak | CORRECT (all reproduced; terminal-singlet parities not stated) |
| C42 | 2159–73 | compass Fourier explicit W | CORRECT |
| C43 | 2174–80 | terminal eigenvalues +1 (N_y), −i (N_x); (0,0) block ±i | CAVEAT: total n(−i) = N_x+N_y |
| C44–C46 | 2181–2217 | U_F symmetries; B_I symmetries; L_q3 = (N_x+N_y)/(2N) | CORRECT |
| C47 | 2219–34 | B_I mode leakage 1/4; "relabeling does not reduce this value" | value CORRECT; relabeling sentence UNSUPPORTED |
| C48–C51 | 2236–96 | B_I 25×19 counts; B_II symmetries, 40×35 numbers, corner states | CORRECT |
| C52 | 2246 title, 2298–2305 | B_II "a regular spectrum"; nearly Poisson ⇒ exact structure | MISLEADING |
| C53–C55 | 2316–69 | modified Grover: parity selection, R, A = C†𝒥K, P_xK, P_yK, Γ identity, V₀UV₀† = iU, V₀R sign | CORRECT (A = C†𝒥K also needs [C,J] = 0, which holds) |
| C56, C58 | 2371–2500 | recorded ⟨r⟩ | not recomputed |
| C57 | 2434–45 | C_G(π/2) | CORRECT |
| C59–C63 | 2512–67 | modified Bell: no symmetry found; quartet fraction 0.926; endpoint ⟨r⟩ 0.4018/0.3988; bulk shifts | numbers CORRECT; C59/C62 CAVEAT (see below) |
| C62 | 2512, 2605 | "chaos is not reached" | CAVEAT |
| C64–C65 | 2589–2635 | summary table, checklist | CORRECT WITH CAVEAT (inherits C52, C62) |

## Key derivations

### M_q and T_q (C7)
In the P₊/P₋ block form, [C,q] = 2(−C₊₋ ⊕ C₋₊) and {C,q} = 2(C₊₊ ⊕ −C₋₋). Unitarity gives ‖C₊₋‖ = ‖C₋₊‖ and ‖C₋₋‖ = ‖C₊₊‖. Hence, with p = ‖C₊₊‖²/2:
- ‖[C,q]‖² = 16(1−p) and ‖{C,q}‖² = 16p;
- M_q = 2 min(p, 1−p);
- M_axis = h₂(p) = h₂(M_q1/2).

For L_route, the Birkhoff average over all permutations is 1, so the maximum is ≥ 1 and L_route ≤ 3/4.

### Exact L* values (C2, C17, C20)
Each closed form was checked against direct evaluation at random (a,b).
- **P:** L(DPD) = (1 + sin²(a+b))/2, so L* = 1/2.
- **B_I:** the retained weight is cos²2a + cos²2b + cos²(a−b) ≤ 3, so L* = 1/4 at a = b = 0.
- **B_II:** L(DB_IID) = (6 − cos²a − sin²b)/8, so L* = 1/2 at (0, π/2).
- **F_p:** L* = 0.0732233047 at (5π/8, π/8), equal to (2−√2)/8. The least-squares Fourier fit of the retained weight has residual 9e−15. This is numerical, not proven.
- **B_II(θ):** L* = 0.5, 0.4654, 0.4437, 0.4582, 0.5 at θ/π = 0, 1/8, 1/4, 3/8, 1/2.

### F_c gauge (C14, C42, C43)
- By hand: F_c h₊ = h₊, F_c v₊ = h₋, F_c h₋ = v₊, F_c v₋ = i v₋, so L_SW = 1/2.
- D = diag(i,−i,1,1) gives the coherent block form (iσ_x)⊕(−1)⊕(i).
- W = (−1)^x diag(−i,i,1,1) satisfies W U_F W† = S(I⊗DF_cD) with error 0.0 on 7×5, 8×6, 6×6 and 5×8.
- Measured degeneracies: n(+1) = N_y, n(−i) = N_x+N_y, n(+i) = 1.

### B_II attribution (C18)
The lead checked this directly against QWProgramming/QWMisc.wl:292. The `"b"` entry is {{1,1,0,0},{0,0,1,1},{0,0,1,−1},{1,−1,0,0}}/√2 in the order (U,D,R,L).
- Its rows are U+D, R+L, R−L, U−D, which are not Bell states.
- Its columns are U±L = Φ± and D±R = Ψ±, which are the Bell states with U = 00, D = 01, R = 10, L = 11.
- Translated to (R,L,U,D), the matrix equals B_IIᵀ exactly. For example, its R row is (1,−1,0,0)/√2, whereas B_II's R row is (1,0,0,1)/√2.
- The author's helper `scripts/coins.py` uses the row version.

### Isospectrality of S C and S Cᵀ (proof, lead re-derived)
(S𝒞ᵀ)ᵀ = 𝒞Sᵀ = 𝒞S⁻¹. Also
(SP₀)(S𝒞)(SP₀)⁻¹ = S P₀ S 𝒞 P₀ S⁻¹ = S (P₀SP₀) 𝒞 S⁻¹ = S S⁻¹ 𝒞 S⁻¹ = 𝒞S⁻¹,
using [P₀,𝒞] = 0 and P₀SP₀ = S⁻¹. So U_{Cᵀ}ᵀ is similar to U_C. Since a matrix and its transpose have the same spectrum, spec U_{Cᵀ} = spec U_C for every coin. The eigenvectors are related by ψ' = conj(SP₀ψ) up to normalization, and |ψ'| is a permutation of |ψ|, so the IPR is the same. This explains why the text found "the same IPR picture" for B_IIᵀ.

### Time reversal
- A = C†P₀K reverses U with A² = 1 (to 2e−16) for P, G, F_c, F_p, B_I and C_G. It fails for B_II and B_II(θ), which are not symmetric.
- **Caveat C29.** Every unitary has an antiunitary reverser with A² = +1: take K in its own eigenbasis. So the RMT-class rule has content only for a structured, local A. This parallels the text's own remark on eigenprojectors (line 1868). For a real walk with no structured reverser, the chaotic reference would be β = 2 (≈ 0.60), and the notes never state this.

### Modified Grover identities (C55)
- U_G(π−θ) = −Γ̂ U_G(θ) Γ̂. Analytically, −Γ̃ C̃(θ) Γ̃ = σ_x ⊕ [[c, is],[is, c]] = C̃(π−θ).
- V₀UV₀† = iU.
- V₀R = (−1)^{N_x+N_y+1} R V₀.
- All three hold to 4e−16 on several sizes.

### Permutation walk (C34)
- P swaps R↔U and L↔D, so the walker moves along 45° staircases and a wall reverses the whole ray.
- With m = min(N_x, N_y), the cycle lengths are 4k+2 for k = 0..m−1, each appearing twice, plus |N_x−N_y| cycles of length 4m. The lengths sum to 4N.
- The spectrum is the union of the corresponding roots of unity.
- Verified on 6 sizes; this is a numerical observation, not a proof.

### Grover tables (C35–C41)
- Exact counting with p_x = (−1)^m, p_y = (−1)^n reproduces every entry of the 40×35 table. The terminal singletons need parities H: ((−1)^{N_x}, (−1)^n) and V: ((−1)^m, (−1)^{N_y}).
- The analytic phases give ⟨r⟩ = 0.3840, 0.3831, 0.3852, 0.3688, with 4, 2, 0, 0 zero gaps.
- The pooled values 0.3894 and 0.3733 are reproduced.

### Bell I (C46–C48)
[B, q₃] = 0, so only the 2(N_x+N_y) wall reversals cross the q₃ split. This gives L_q3 = (N_x+N_y)/(2N), matching numerics.

### Bell II (C50–C52)
- On 40×35: n(±1) = 1 each, 2799 levels in (0, π), ⟨r⟩ = 0.3923, 14 zero gaps, 5304 quartet levels.
- **The quartet count is exactly 4(N_x−1)(N_y−1)** on 10 sizes (+4 on commensurate 18×12 and 16×16). The quartet subspace is exactly U-invariant.
- Bulk mechanism: M B_II M = diag(1,−1,1,−1) B_II with M = diag(1,−1,−1,1). This gives U(k + (3π/2)(1,1)) = i M U(k) M (to 5e−16). In real space, Z = e^{−i3π(x+y)/2} M satisfies Z U Z† = iU on bulk links, but at wall links the phase is −1 instead of i.
- **C52 (misleading).** ⟨r⟩ = 0.392 is not resolved by symmetry, and the walk has an exact, unexplained quartet structure. A Poisson-like value can result from superposing hidden independent sectors. Calling it "a regular spectrum" is not justified.
- Corner states: one state at each of ±π/6 and ±5π/6, with IPR 0.200.

### Modified Bell (C59–C63)
- Quartet fraction 2640/2852 = 0.9257 at θ = 0 and π, and 0 inside.
- No spectral relation was found between θ and π−θ.
- Endpoint ⟨r⟩ values and the bulk eigenphase shifts reproduce.
- **C62 caveat.** "Chaos is not reached" rests on a restricted symmetry search on one 7×5 rectangle. An intermediate ⟨r⟩ is equally consistent with unresolved sectors.

## Not verified
- The restricted symmetry searches were not rerun.
- The modified-Grover and modified-Bell ⟨r⟩ tables were not recomputed (only the modified-Bell endpoints).
- The IPR figures were not checked.

## Most important problems (ranked)
1. **C18:** wrong code attribution of B_II (it is B_IIᵀ). Spectrally harmless, by the isospectrality identity above.
2. **C52:** "regular spectrum" for B_II is unsupported, because sectors are unresolved and there is a hidden quartet structure. The β = 2 reference is missing.
3. **C29:** the time-reversal rule needs a structured reverser.
4. **C62:** "chaos is not reached" for modified Bell rests on a restricted search on a single size.
5. **C2/C17/C20:** three L* values called numerical bounds are exact closed forms. F_p's is (2−√2)/8 numerically.
6. **C47:** the relabeling sentence is unsupported.
7. **C43:** n(−i) = N_x+N_y in total.
8. **Minor:** C14 relative factor −i; C54 needs [C,J] = 0; C38 terminal parities; C34 cycle structure.


---

# Appendix D

## A1 — Exact integrability chapter (main2 1145–1536; main 2835–3517)

Scripts: scratchpad/audit/a1/ (walk.py, checks.py → checks_out.txt, cages.py, generic_commutant.py).
Conventions: identical in both files and to main2 ch. 1. Sizes tested: 1×1, 1×4, 2×2, 2×3, 2×7, 3×3, 3×4, 3×5, 4×4, 4×6, 5×7, 6×6, 6×9.

## Caging (main2 ~1513–1534; main ~3374–3460)
- Every cage is an exact eigenvector (residual exactly 0, all sizes):
  - bulk Φ⁺_{x,y} (+1) and Φ⁻_{x,y} (−1), where Φ⁻ carries checkerboard signs (+,−,−,+) on (x,y),(x,y+1),(x+1,y),(x+1,y+1);
  - wall half-plaquettes (+1): bottom (x,1):L+U & (x+1,1):R+U; top (x,N_y):L+D & (x+1,N_y):R+D; left (1,y):R+D & (1,y+1):R+U; right (N_x,y):L+D & (N_x,y+1):L+U;
  - corners (+1): (1,1):R+U, (N_x,1):L+U, (1,N_y):R+D, (N_x,N_y):L+D.
- Each plaquette gives both a +1 and a −1 cage. There is no −1 wall or corner cage: a wall-odd Φ⁻ folds to zero.
- +1 family: (N_x−1)(N_y−1) + 2(N_x−1) + 2(N_y−1) + 4 = N+N_x+N_y+1 vectors. The rank is N+N_x+N_y = n(+1) for every size, so there is exactly one linear relation: the checkerboard-signed sum of all +1 cages vanishes, because each |x,y,d⟩ appears in exactly two cages with opposite staggered sign. main.tex 3451–3454 states this (calling it an "Euler syzygy" without explanation). **main2 omits it, so its count is off by one.**
- −1 family: the (N_x−1)(N_y−1) Φ⁻ together with u⊗d have rank n(−1) and span the −1 eigenspace. u⊗d is orthogonal to the Φ⁻. **main2 calls u⊗d a "compact cage", but it is extended.** So one of the 2N+2 flat states is not compact; the overviews (main2:1175–1178, main:2862–2864) should say so.

## Findings (ranked)
1. **INCORRECT — main2:1167–1170.** "I_x, I_y … generate a maximal abelian subalgebra of dimension D" is false. The algebra generated by I_x and I_y alone has dimension N_xN_y+N_x+N_y (equal to the number of sectors: numerically 8, 15, 23, 34, 47, 48, 69, 24 for the sizes tested). U_G must be added to reach D. main:2858 states this correctly.
2. **INCORRECT — main:3369–3372.** The claim that the acoustic ψ± "excite the quadrupole a−b whenever c_x≠c_y" swaps the monopole and quadrupole components. From Eq. (psidisp):
   - amplitude on a−b ∝ 2e^{iφ}+c_x+c_y = ±2i sin φ ≠ 0 always (pure quadrupole content);
   - amplitude on a+b ∝ c_y−c_x, which vanishes iff c_x=c_y.
   Verified numerically. This undercuts the "monopole pressure drives sound" narrative.
3. **Count/wording — main2 caging paragraph:** the off-by-one and the "compact" u⊗d described above.
4. **MISLEADING terminology.** The math is right: the joint spectrum of {I_x, I_y, Re U, Im U} is simple, giving D distinct tuples even for 6×6, where U has only 34 distinct eigenvalues. But "complete quantum Liouville integrability" and "maximal abelian subalgebra" are vacuous by themselves for a finite unitary, since any U plus a basis splitting its degeneracies gives a MASA. The genuine content is:
   - two strictly local (nearest-neighbour) charges built without diagonalizing U;
   - sectors of dimension ≤ 4 independent of N;
   - charges that are not functions of U.
5. **Not Grover-specific.** I_x and I_y commute with U_C for every coin with [C,σ_x]=[C,σ_y]=0. A random coin of that class still gives sectors of dimension ≤ 4 with simple spectrum, but no flat bands (generic_commutant.py). Only the flat bands, the simple dispersion and the cages are Grover-specific; the chapter presents integrability as a Grover property.
6. **Minor:**
   - K_corner is undefined in main2 (in main it is a forward reference to main:4788).
   - σ_x and σ_y are called "projectors"; they are reflections (σ = 1−2P).
   - h₋ and v₋ are each called "irreducible"; together they form the 2-dimensional E irrep of C₄ᵥ.
   - ψ_n (time step) clashes with the mode index n.
   - [I,S]=0 is asserted without proof.
   - "H and V communicate only through the monopole" is a metaphor, not a theorem.
   - The edge-block reduction should say that the c (or d) basis vector is dropped.
   - The "acoustic wave equation" holds only on the (2N−2)-dimensional H_disp. It becomes a genuine leapfrog wave equation with c² = 1/2 only after the staggering χ_n = (−1)ⁿψ_n, i.e. near φ = π, where cos φ ≈ −1 + (k²+q²)/4.

## Verified exact (CORRECT)
- G's multipole form; σ = 1−2P; the D₂ decomposition; the Schur "iff"; L_SW = 0 and the 10 forbidden cells; G's permutation invariance.
- Method of images: M_x, M_y are commuting fixed-point-free involutions on the 2N_x×2N_y torus. V†V = 1 and VV† = P_even with trace D, so V is an isometry onto the D-dimensional even sector. S_tV = VS and U_tV = VU hold at all walls and corners.
- I_x = V† cos k̂ V equals the explicit nearest-neighbour formula and its T± channel form, including N_x = 1. It is Hermitian and local.
- [I_x,I_y] = [I,S] = [I,U_G] = 0. The boundary-commutator formula holds for a random C.
- The (I_x,I_y) eigenvalue labels separate the sectors one to one (no gcd condition needed), and the sector projectors are polynomials in I_x, I_y.
- U_mn, its characteristic polynomial, the dispersion cos φ = −(c_x+c_y)/2 and the four eigenvectors with their normalizations; edge blocks, K₀₀ and the terminal singletons.
- n(+1) = N+N_x+N_y, n(−1) = N−N_x−N_y+2, and 2N−2 dispersive states for all sizes, including 1×1 and 1×4.
- The quartic identity (U²−1)[U²+(I_x+I_y)U+1] = 0 holds exactly on H. U+U† = −(I_x+I_y) holds on H_disp only.
- The two-ray identity G(|d₁⟩+|d₂⟩) = |d₃⟩+|d₄⟩.

## main vs main2
main2 drops several things main has: the M-property statements, M T M = T†, the label table, the explicit Φ± and the cage relation. main2 alone contains the incorrect "I_x, I_y generate D" overview and the undefined K_corner. main alone contains the incorrect monopole/quadrupole remark.


---

# Appendix E

## A2 — IPR anatomy and side ratio (main2 1536–2122)

Scripts: scratchpad/audit/a2/ (walk.py, t1_ipr_families.py, t2_degeneracy.py, t3_sectors_basis.py, t4_morph.py, t5_flatcount.py). Independent implementation. This range has no counterpart in main.tex.

**Bottom line.** The closed-form chain is exactly right, and every table and atlas number reproduces. The problems are:
- the degeneracy/zero-gap mechanism;
- a false orthogonality claim;
- the "side ratio" framing;
- missing state families;
- bounds that are stated as if attained but are not.

| id | location | claim | verdict |
|---|---|---|---|
| C1 | 1550 | scalar cos·cos wave: N·IPR = 9/4 | CAVEAT: only for m ∉ {0, N_x/2} (same for n) |
| C2 | 1553–1563 | P = incoherent sum of 3 separable patterns | CORRECT |
| C3 | 1564–1575 | \|e^{iφ}+c_y\|² = 1−c_x c_y; weights sum to 1 | CORRECT |
| C4 | 1576–1582 | f²+g² = 2/N_x; N·IPR < 9/4 | CORRECT (pressure/dipole wording is analogy only) |
| C5 | 1586–1593 | Σf⁴ = Σg⁴ = 3/(2L), Σf²g² = 1/(2L) | CORRECT for m ∉ {0, L/2}; at m = L/2 all equal 1/L; at m = 0 Σf⁴ = 1/L |
| C6 | 1594–1599 | N·IPR = 9/4 − 3w_ab(1−w_ab) − 4w_c w_d | CORRECT |
| C7 | 1600–1612 | N·IPR = 5/4 + [δ²(1+cos²φ)+δ⁴]/(2 sin⁴φ) | CORRECT (hand derivation; numerics agree to 4e−15) |
| C8 | 1617–1621 | flat floor 5/4 | CAVEAT: lower limit of the formula, attained only if gcd g > 1 (δ = 0) |
| C9 | 1622–1635 | upper envelope (1−a+a²)/(1+a)² + 5/4 | CAVEAT: approached, never attained (attainment needs c_x or c_y = ±1, i.e. non-modes or axial modes) |
| C10 | 1637–1639 | whole cloud pinched into [1.25, 1.5] at band edges | CAVEAT: the axial family reaches down to 1 |
| C11 | 1640–1648 | cusp 9/4 at ±π/2, slope ±3, "saddle point" | CAVEAT: slope per radian (±3π on a φ/π axis); 9/4 only as N → ∞ |
| C12 | 1655–1669 | axial curve 3/2 − 2a/(1+a)² | CORRECT; misses the (0, N_y/2) state |
| C13 | 1670–1684 | m = N_x/2 curve, minimum 9/8 | formula CORRECT; 9/8 never attained; "Nyquist" is a misnomer (k = π/2 is not the Nyquist wavenumber π) |
| C14 | 1539–1546, 1652–1656 | "every single curve derived" | INCORRECT: uniform N·IPR = 1 states are missing |
| C15 | 1837–1841 | continuum-rectangle remarks | MISLEADING |
| C16/C19 | 1842–1862, section title | side ratio / commensurability; coprime = "incommensurate analogue" | MISLEADING |
| C17 | 1850–1853 | integrability, unfolding, flat counts for all (N_x, N_y) | CORRECT |
| C18 | 1854–1867 | ±π/2 states exist iff g > 1; exactly g−1 interior modes | CORRECT (proof valid) |
| C20 | 1868–1871 | swap pairs degenerate | CORRECT but very incomplete |
| C21 | 1871–1876 | zero gaps 12 (20×15), 6 (40×35), 0 coprime | counts CORRECT; mechanism INCORRECT |
| C22 | 1875–1878, Fig. (b) | off-curve circles = numerical mixing, restored by resolving (I_x, I_y) | CORRECT WITH CAVEAT |
| C23 | card 1815 | coprime: "every dot hits Eq. (iprclosedform)" | CAVEAT: axial dots follow Eq. (ipraxial) instead |
| C24 | card 1816 | g > 1: g−1 van Hove pairs, swap mixes, shift period 2N/g | PARTLY CORRECT |
| C25 | 1879–1884 | flow to COE ⟨r⟩ ≈ 0.531 | not verified here (see A4) |
| C26 | 1897–1907 | morphology table | CORRECT |
| C27 | 1911–1913 | panels (a), (b), (c) mutually orthogonal | INCORRECT |
| C28 | 1913–1922 | corner/plaquette IPR; basis freedom | CORRECT |
| C29 | 1923–1938 | panels (d)–(f) | CAVEAT: the canyon is near-zero (N·P ≤ 0.057), not zero |
| C30 | 2016–2118 | atlas values | CORRECT (wall state is 123.5, printed [124]) |

## Key derivations
- **Lattice sums.** Expand cos⁴, sin⁴, cos²sin² in multiple angles. Σ_j cos 2θ_j = 0 unless m ≡ 0 (mod L), and Σ_j cos 4θ_j = 0 unless m = L/2, where it equals −L. This gives C5.
- **IPR in terms of weights.** Write P = A·F² + B·G_x² + C·G_y², with F = f_m f_n, G_x = g_m f_n, G_y = f_m g_n, and A = w_ab, B = w_c, C = w_d. Then
  N·ΣP² = (9/4)(A²+B²+C²) + (3/2)(AB+AC) + BC/2,
  which with A+B+C = 1 equals 9/4 − 3A(1−A) − 4BC.
- **Closed form.** Put c_x = c+δ, c_y = c−δ, with c = −cos φ and s = sin φ. Then A = ½ + δ²/(2s²) and BC = [s⁴ − 2δ²(1+c²) + δ⁴]/(16 s⁴), which gives C7 exactly.
- **Axial family (m = 0).** A = 2/(3+c_y) and C = (1+c_y)/(3+c_y), so N·IPR = 3/2 − 2a/(1+a)², which lies in the open interval (1, 3/2).
- **m = N_x/2 family.** N·IPR = 3/2 − 2C(1−C) with C ≤ ¼, so N·IPR ≥ 9/8. Equality needs n = N_y/2, but that mode is exactly uniform (N·IPR = 1) and is excluded from this family.
- **Missing uniform states** (lead re-derived this). Take (m,n) = (0, N_y/2): c_x = 1, c_y = 0, φ = 2π/3. The weights on a, b, d are each 1/3. Since f_{N_y/2}(j)² = g_{N_y/2}(j)² = 1/N_y for every j, P is exactly uniform and N·IPR = 1. The same holds for (N_x/2, N_y/2) (φ = ±π/2) when both sides are even. The point (±2π/3, 1.000) is in Figures/m2_ipr_20x15_disp.dat and no curve explains it.
- **Floor violation.** 5/4 is not a bound for every eigenvector. Inside the 4-dimensional ±π/2 eigenspace on 20×15, a mixture reaches N·IPR ≈ 1.02.

## Degeneracies (gcd question)
- **Basis-independent statements** (they concern eigenvalues): ±π/2 iff g > 1, zero-gap counts, degeneracies.
- **Basis-dependent statements:** the IPR of any vector in a degenerate eigenspace. On 20×15, random vectors in the (10,12)/(12,10) eigenspace give N·IPR ∈ [1.14, 1.52], and in the ±π/2 eigenspace N·IPR ∈ [1.02, 1.78]. The red circles in Fig. (b) are artifacts of the basis that `np.linalg.eig` picks.
- **Joint diagonalization** of (I_x, I_y, U) on 20×15 is non-degenerate (minimum gap 5.6e−6). Every one of the 598 dispersive states then lies on its own analytic curve (generic, axial, m = N_x/2, or uniform), not all on Eq. (iprclosedform).
- **Zero-gap counts.** Counting in (0, π) inside D₂ sectors gives 12 on 20×15 and 6 on 40×35, both analytically and by direct diagonalization; coprime examples give 0. The text does not say it counts on the half circle. Full-circle counts are twice as large.
- **Mechanism breakdown:**

| | total | interior swap pairs (the text's mechanism) | edge swaps | same-parity van Hove pairs | other coincidences |
|---|---|---|---|---|---|
| 20×15 | 12 | 2 | 2 | 2 | 6 |
| 40×35 | 6 | 2 | 2 | 2 | 0 |

- **"Other" coincidences** are exact identities among cosines of rational multiples of π. Examples: (10,12)/(12,10) via cos 4π/5 − cos 3π/5 = −½, (10,9)/(16,5), (10,6)/(4,10), (8,5)/(10,3). 16 of the 21 degenerate groups on 20×15 are of this kind.
- **Exact dispersive degeneracies also occur when gcd = 1.** Examples: 3×2 has (1,1)/(2,0), 16×9 has (0,6)/(8,3), 6×5 has (3,4)/(4,3). 123 coprime rectangles up to 40×40 have them. In every case found the partners lie in different D₂ sectors, so there is no zero gap within a sector. This is an observation, not a proof.

## Other
- **C27.** |⟨a|c⟩| = 0.088 and |⟨b|c⟩| = 0.169; only (a) ⊥ (b), which have disjoint supports. At site (1,1) the corner state is (h₊+h₋+v₊+v₋)/2, and every component of ψ₂₂^(+1) is positive there. Fix: "linearly independent eigenvectors of the same λ = +1 eigenspace".
- **C15/C16/C19.** Everything in this subsection depends on g and on the small prime factors of N_x, N_y, not on the ratio N_x/N_y: 3×2 (g = 1) and 21×14 (g = 7) have the same ratio but different spectra. The continuum parameter would be (L_x/L_y)². Whether an orbit on an invariant torus is periodic depends on its direction, not on the side ratio.
- **C30.** All six table rows reproduce, e.g. (c) 2.1266 / 3.830 / 0.2914 and (f) 2.1877 / 3.860 / 0.1666. All 16 atlas values reproduce. Mode (1,1) gives 1.28, not ≈ 1.25, because of the 1/sin⁴φ amplification near φ ≈ π.

## Most important problems (ranked)
1. **Zero-gap/degeneracy mechanism (C20–C24).** The counts are right, but swaps explain only 2 of 12 (20×15) and 2 of 6 (40×35). Exact degeneracies also occur on coprime rectangles, across D₂ sectors.
2. **"Mutually orthogonal" is false (C27).**
3. **"Side ratio" framing (C15/C16/C19):** the controlling quantity is the gcd and number theory, not the ratio.
4. **Missing uniform N·IPR = 1 states (C12–C14);** the 9/8 minimum is never attained.
5. **Bounds presented as attained (C8, C9, C11);** 5/4 fails for mixtures within degenerate spaces.
6. **Minor wording:** "entire cloud", "every dot", slope units, "Nyquist", "zero canyon", [124], unstated half-circle convention.


---

# Appendix F

## A3 — Entanglement entropy and 31×23 DOS (main2 2122–2874)

Scripts: scratchpad/audit/a3/ (walk.py, check_disp.py, check_degenerate.py, check_flat.py, check_flat_space.py, check_bounds.py, check_duality.py, check_31x23.py, check_integrals.py).

main.tex has no counterpart to this range.

Conventions:
- H = H_x⊗H_y⊗C⁴. This factorization is exact because Ω is a Cartesian product.
- Cut S_x: the coin is assigned to the y side. Cut S_y: the coin is assigned to the x side. S_cp is the (position | coin) cut. The text states all three explicitly.
- Entropies are in bits.

| id | lines | claim | verdict |
|---|---|---|---|
| E1 | 2125–2156 | tripartite H; cuts; ranges | CORRECT |
| E2 | 2162–2165 | Σ f_m g_m = 0; ff, gf, fg orthonormal | CAVEAT: for m=0 or n=0 only 2 terms exist (g₀ undefined) |
| E3 | 2167–2178 | Schmidt form; spec ρ_coin = (w_ab, w_c, w_d, 0) | CORRECT for analytic/resolved eigenvectors (error ≤ 3.4e−15 on 7 rectangles) |
| E4 | 2181–2186 | weights in terms of δ, φ | CORRECT |
| E5 | 2190–2200 | closed form for S_cp | CAVEAT: needs a nondegenerate eigenvalue (true on 19×13, false on 20×15) |
| E6 | 2202–2207 | majorization in \|δ\|, Schur concavity | CORRECT |
| E7 | 2209–2226 | rank ≤ 3; 3/2 ceiling | CAVEAT: supremum, not attained on coprime rectangles (19×13 max 1.49981) |
| E8 | 2227–2243 | S_min = h₂(1/(1+\|c\|)) | CAVEAT: attained only by axial modes with \|φ\| > π/2; it is a log-cusp with vertical tangent, not a "V" |
| E9 | 2244–2255 | product state at ±π/2 | CAVEAT: limits only; no lattice eigenstate at π/2 is a product state |
| E10 | 2158, 2176, 2251 | "inverse duality" IPR ↔ S_cp | MISLEADING |
| E11a | 2263–2275 | corner/uniform 0; wall h₂(1/4) = 0.811; Φ⁺: 1.5 bits | CORRECT |
| E11b | 2272–2274 | ρ_coin(Φ⁻) = ½\|d⟩⟨d\| + … | INCORRECT |
| E11c | 2263 | "exact entanglement quantization" | MISLEADING |
| E12 | 2275–2277 | resolved flat states: S ∈ (0, 1.5]; d dark at +1, s dark at −1 | INCORRECT |
| E13 | 2278–2287, Fig. 1(b) | commensurate swap mixtures reach rank 4, toward 1.79 bits | MISLEADING (basis artifact) |
| E14 | card 2429 | "axis area law" | math CORRECT, name MISLEADING |
| E15 | 2459–2479 | ρ_x rank 2; S_x = h₂(w_c) < 1 | CORRECT for resolved eigenvectors |
| E16 | 2480–2486 | chaotic states reach log₂ N | CAVEAT: unsupported in this range |
| E17 | 2488–2513 | garland law, U-shape, endpoints, ceiling | CAVEAT: middle branch attained only if N_x even |
| E18 | 2519–2527, Fig. 2 caption | "each garland carries N_y modes" | INCORRECT count (2N_y labels, 4N_y eigenstates; 24+9·52 = 492 on 19×13) |
| E19 | 2528–2539 | S_x = S_y iff δ = 0 or φ = ±π/2 | CORRECT (omits: on coprime rectangles no mode satisfies either condition) |
| E20 | 2698–2705 | 31×23 counts; no degeneracies | CORRECT (reason: both sides prime ≥ 7, not coprimality) |
| E21 | Fig. 3(b) | sector staircases 191/176/180/165, total 712 | CORRECT |
| E22 | Fig. 3(c) | log van Hove peak at π/2 | CORRECT in the continuum limit |
| E23 | 2809–2821 | dispersive IPR ∈ [5/(4N), 9/(4N)] | INCORRECT (axial modes go down to 1/N, m = N_x/2 modes to 9/(8N)) |
| E24 | 2823–2838 | commuting set, "maximal abelian", "Liouville" | math CORRECT, terminology MISLEADING |
| E25 | 2840–2867 | lesson formulas | CORRECT except the N·IPR line, which is INCORRECT for axial and m = N_x/2 modes |

## Key derivations

**E3 (Schmidt form).** Grouping Eq. (psidisp) by envelope:
ψ = |ff⟩⊗[(e+c_y)h₊ − (e+c_x)v₊]/(2 sin φ) + |gf⟩⊗(−s_x h₋)/(2 sin φ) + |fg⟩⊗(s_y v₋)/(2 sin φ).
- The spatial factors are orthonormal by E2. The coin factors are orthogonal, since the first lies in span{h₊,v₊}.
- Using |e^{iφ}+c_y|² = 1 − c_x c_y, the weights are
  w_ab = (1 − c_x c_y)/(2 sin²φ), w_c = s_x²/(4 sin²φ), w_d = s_y²/(4 sin²φ).
- They sum to 1 because 4 sin²φ = 4 − (c_x+c_y)².

**E6 (majorization).** w_ab ≥ ½ ≥ w_c + w_d. Moreover min(w_c, w_d) = ¼ − (2|c||δ| + δ²)/(4 sin²φ) decreases with |δ|, while w_ab increases. So larger |δ| majorizes, and S_cp decreases with |δ| (Schur concavity).

**E11b / E12 (flat states).**
- Both ψ^(+1) and ψ^(−1) contain a+b = √2|ff⟩⊗|s⟩ (lead re-derived this from Eqs. psiflatp/psiflatm). So for both:
  ρ_coin = w_s|s⟩⟨s| + w_h|h₋⟩⟨h₋| + w_v|v₋⟩⟨v₋|,
  and **d is dark at both λ = ±1**, while s is not dark at λ = −1.
- With a = cos²(k/2) and b = cos²(q/2):
  - λ = +1: w_s : w_h : w_v = 2ab : (1−a)b : a(1−b);
  - λ = −1: w_s : w_h : w_v = 2(1−a)(1−b) : a(1−b) : (1−a)b.
- Equal weights occur at a = b = 1/3 (+1) or a = b = 2/3 (−1), so sup S_cp = log₂ 3 ≈ 1.585 > 1.5.
- Numerics: on 19×13, S_cp ∈ [0.033, 1.5817] (+1) and [0.095, 1.5817] (−1); ⟨d|ρ|d⟩ ~ 1e−16.
- For Φ⁻, the vertex signs (−,+,+,−) drop out of ρ_coin = Σ|a_i|²|coin_i⟩⟨coin_i|. So ρ_coin(Φ⁻) = ρ_coin(Φ⁺) = ½|s⟩⟨s| + ¼|h₋⟩⟨h₋| + ¼|v₋⟩⟨v₋|. The value 1.5 bits is still right, but the stated ρ is wrong.
- Basis-independent check: the operator 1⊗|d⟩⟨d| restricted to E₋₁ has rank exactly 1 (9×7, 8×6, 6×6), with range u⊗d. So no compact λ = −1 state contains d.

**E11c / E13 (basis dependence).**
- The flat eigenspaces are 767- and 661-fold degenerate on 31×23. "Quantized" entropies belong to particular non-orthogonal vectors (cages), not to the eigenspace. For example, superposing the four corner traps gives 1.5 bits, and two opposite corners give 1 bit.
- The basis-independent fact is that P_d restricted to E₊₁ has rank 0, so S_cp ≤ log₂ 3 for every λ = +1 eigenvector.
- On 20×15 the "rank-4, 1.79-bit" points come from the arbitrary basis that `np.linalg.eig` returns inside degenerate D₂-sector eigenspaces. Sampling those subspaces gives sup S_cp ≈ 1.792, and the same data have S_x up to 2.16, which breaks the advertised S_x < 1. In the resolved (I_x, I_y) basis, S_cp ≤ 1.5 and S_x < 1 hold.
- The 20×15 multiplets (16 doublets, 3 triplets, 2 quadruplets) are not only swap pairs. Examples: (0,6) ~ (4,5) ~ (8,0) via cos(π/5) − cos(2π/5) = ½, and (0,10) ~ (4,9) ~ (10,5) ~ (12,3). In 11 of 21 multiplets the partners lie in different D₂ sectors.

**E10 (inverse duality).** This is a monotone relation at fixed φ for interior modes only.
- Axial modes break it. At |cos φ| = ½ an axial mode has both the lowest S_cp (h₂(2/3) = 0.918) and the lowest N·IPR (1.056 < 1.25).
- On 19×13, 20 of the 30 axial modes with φ > 0 are such counterexamples.
- Spearman correlation is −0.99 for generic modes but −0.62 over all dispersive modes.

**E15.** S_x = h₂(w_c). Since w_c ≤ ½, with equality only at (0,0), S_x < 1. A stronger basis-independent form holds: any eigenvector of I_x has ρ_x supported on span{f_m, g_m}, so S_x ≤ 1 for every one of them.

**E20 (31×23, no degeneracies).** Full 2852×2852 diagonalization gives:
- n(+1) = 767, n(−1) = 661, and 712 levels in (0, π);
- agreement with the analytic phases to 4.9e−15;
- minimum spacing 2.7e−5.

Proof that 31×23 has no degeneracies:
1. For an odd prime p, cos(πm/p) lies in Q(ζ_p)⁺.
2. A degeneracy needs cos(πm/p) − cos(πm'/p) = cos(πn'/q) − cos(πn/q), and this common value lies in Q(ζ_p) ∩ Q(ζ_q) = Q.
3. {cos(2πk/p)}_{k=1..(p−1)/2} is a Q-basis of Q(ζ_p)⁺, with 1 = −2Σ_k cos(2πk/p). For p ≥ 7 this forces m = m', and then n = n'.
4. The argument fails for p = 3 and 5. This is why the coprime 4×3, 6×5 and 9×4 are degenerate.

**E21.** 𝒫_x acts on 𝒦_mn as (−1)^m and 𝒫_y as (−1)^n. Counting gives 16·12 − 1 = 191, 16·11 = 176, 15·12 = 180, 15·11 = 165, total 712. All reproduced.

**E22.** In the continuum, the density of x = φ/π is ρ(x) = (2/π) sin(πx) K(sin πx). It diverges logarithmically at π/2 and vanishes linearly at the band edges. Normalization 1.00002. The figure histogram (32 bins, raw, no unfolding, 712 levels) is reproduced.

## Most important problems (ranked)
1. E12: the resolved flat-state claims are wrong. d is dark at both λ = ±1, and sup S_cp = log₂ 3.
2. E11b: ρ_coin(Φ⁻) is wrong.
3. E13/E11c: the "1.79-bit rank-4" points and the "quantization" are basis artifacts. The same numerics violate S_x < 1.
4. E23/E25: the IPR bounds [5/4, 9/4]/N contradict the section's own axial and m = N_x/2 formulas.
5. E10: "inverse duality" is overstated.
6. E13/E20: "coprime ⇒ nondegenerate" is false; the right criterion for 31×23 and 19×13 is that both sides are primes ≥ 7.
7. E7–E9, E17, E18: suprema stated as attained values; log-cusp, not V.
8. E18: garland mode count.
9. Terminology: "area law", "Kelvin", "Huygens", "acoustic", "Liouville / maximal abelian".


---

# Appendix G

## A4 — Integrability breaking by C_G(θ) (main2 2874–3706; main 3517–4437)

Scripts: scratchpad/audit/a4/ (walk.py, t1–t10, t*_out*.txt).

**Conventions.** main and main2 agree. Two notation problems:
- V₀ is used in main2 l.3036 but defined only in main.tex l.2363–2366.
- main2 l.3030 writes A = 𝒞†𝒥K, while main2's general construction is 𝒞†P₀K. Both are valid here because [C_G, J] = 0, but the text should say so.

**How ⟨r⟩ was recomputed.**
- ℛ = ±1 is resolved exactly, giving two sectors of dimension 2N each.
- Only ε = −arg λ ∈ (1e−7, π − 1e−7) is kept. This window removes the flat levels and is the independent window, because 𝒫_xK pairs ε ↔ −ε inside each sector.
- No unfolding. n is the number of ratios, pooled over both sectors.

## Verdicts

**C1 — Coin definition (m2 2894–2920; m 1716–1747): CORRECT.**
- C_G = G e^{−iθV}, with V Hermitian, G unitary and [G,V] = 0 (V lives in G's −1 eigenspace).
- Coherent form: σ_x ⊕ [[−c, is],[is, −c]].
- It matches scripts/gen_main2_data.py::coin_CG to 5e−16.
- C = Cᵀ. Eigenvalues {+1, −1, −e^{±iθ}}. [C,J] = [C,G] = 0.

**C2 — Physical description (m2 2921; m 3568–3576): math CORRECT; the "gyrotropic / Coriolis deflection" analogy is MISLEADING.**
- Gyrotropic and Coriolis couplings are handed (antisymmetric generator) and break reciprocity and time reversal.
- Here the coupling is symmetric, and time reversal with A² = +1 survives.
- Minor: main calls the deflection phase "−i", but the entry of C̃ is +is.

**C3 — L* = L = ½ sin²θ (m2 3009–3021): CORRECT.**
- 4[1 − L(DCD)] = 2 + 2t − 2(1+t)(u+v) + 2t(u²+v²) + (4−2t)uv. This matches numerics to 4e−15.
- The function is separately convex in u and v, so its maximum is at a vertex: the values are 2+2t, 2t, 2t, 2.
- So L* = (1−t)/2 = ½ sin²θ.
- Caveat: "gauge-irremovable" holds only with respect to this gauge family. It does not show unitary inequivalence to every zero-leakage walk.

**C4 — M_dir = cos²θ: CORRECT.** M_q1 = min(1+s², c²) = c², and M_q2 = M_q3 = 1.

**C5 — Counterexample C′: CORRECT.** L(C′) = 3/8 and L*(C′) = 0.

**C6 — Broken and surviving symmetries (m2 3027–3032): CORRECT.**
- Broken: ‖[U,𝒫_x]‖ = sin θ and ‖[U,I_x]‖ = ½ sin θ, and likewise for y.
- Surviving: ℛ; 𝒫_xK and 𝒫_yK; and both 𝒞†𝒥K and 𝒞†P₀K, which reverse U with A² = I and commute with ℛ.
- On squares, τ also survives, so the proviso N_x ≠ N_y is needed.

**C7 — "Four uniform/checkerboard eigenstates survive": CORRECT WITH CAVEAT.**
- All four are exact eigenstates (verified to 1e−16).
- **New finding:** when gcd(N_x,N_y) > 1, additional θ-independent exact ±1 eigenstates survive. The lead reproduced these counts independently:

| size | gcd | n(+1) = n(−1) |
|---|---|---|
| 5×3, 7×5, 11×7 | 1 | 1 |
| 6×3 | 3 | 3 |
| 10×5 | 5 | 5 |
| 9×6 | 3 | 9 |
| 6×4 | 2 | 8 |
| 8×4 | 4 | 10 |
| 12×8 | 4 | 18 |
| 20×15 | 5 | 15 |
| 6×6 | 6 | 10 |

- So "the four survive" and "the 2N+2 cages melt" hold as stated only for coprime sides.
- The (0,π) window removes these states, so the ⟨r⟩ values are unaffected.

**C8 — U(π−θ) = −Γ̂U(θ)Γ̂ and the π/2 spectral rotation: identities CORRECT.**
- V₀ℛ = (−1)^{N_x+N_y+1} ℛV₀, and V₀² = ±Γ̂.
- At θ = π/2 on odd×odd rectangles, every level in (0,π) appears twice, mirrored about π/2. The entry 0.548 is therefore not an independent sample, and its error bar is about √2 too small.

**C9 — Each charge is controlled by its own channel: CORRECT.**
- [I_x, 𝒞] = ½(|1⟩⟨1| + |N_x⟩⟨N_x|) ⊗ I ⊗ [σ_x, C], exactly.
- Example C₁ = G e^{−iθV′} with V′ = |h₊⟩⟨h₋| + h.c.: [U, I_y] = 0 while [U, I_x] ≠ 0.
- Not mentioned in the text: this coin also breaks ℛ and 𝒫_x.

**C10 — "Breaking one charge never produces chaos": CORRECT WITH CAVEAT.** The claim is true but not proved in the text.
- The "quantum Liouville / degree-of-freedom counting" argument is invalid on its own, because any finite unitary has D commuting projectors.
- The valid argument (essentially main.tex item 4):
  - Each I_y sector is a 1D problem in which only R and L move in x.
  - The Bloch determinant is a Laurent polynomial in e^{ik} of degree ±1, so there is at most one propagating pair per quasienergy.
  - Each sector is therefore a single-channel cavity with a rigid ladder of levels.
- Numerics: ⟨r⟩ = 0.81–0.83 within one I_y sector (picket fence), and 0.39–0.42 with only 𝒫_y resolved.
- There are N_y+1 sectors, not N_y. The value ⟨r⟩ ≈ 0.39 arises only from superposing many ladders.

**C11 — "Only ℛ survives" (m 3660): CAVEAT.** This is not proved exhaustive. The antiunitaries, and τ on squares, also survive.

**C12 — Splash overlap i s⟨f_p,g_m⟩⟨g_q,f_n⟩: CORRECT** (to 2e−16).
- Caveat: the node is at the half-site mirror y = ½, not at y = 1.
- The coupling is long-range in mode space, decaying roughly as 1/|p−m|.

**C13 — Cage melting: CORRECT WITH CAVEAT.**
- ‖UΦ − Φ‖ = |1 − e^{iθ}|/√2, exactly.
- At vertices with outward pair R+D or L+U, the factor is (1 − e^{+iθ}), not (1 − e^{−iθ}).
- Not all cages dissolve: the uniform states survive, plus the gcd states from C7.

**C14 — Linear fan-out of the flat bands: CORRECT.**
- The projected generator P𝒱P has rank 278 of 279 on the +1 band and 216 of 217 on the −1 band.
- main's statement that "normally levels shift only quadratically" is wrong for unitary perturbations, where the first-order term is generic. Here it vanishes because 𝒫_x𝒱𝒫_x = −𝒱.

**C15 — ⟨r⟩ tables for θ > 0: REPRODUCED exactly.**

| size | θ | ⟨r⟩ | n |
|---|---|---|---|
| 19×13 | π/32, π/16, π/8, π/4, π/3 | 0.478, 0.481, 0.490, 0.508, 0.526 | 489 |
| 20×15 | same | 0.496, 0.532, 0.512, 0.501, 0.524 | 581 |
| 23×17 | same | 0.449, 0.482, 0.512, 0.496, 0.525 | 777 |
| 31×23 | π/32, 0.05π, π/16, π/4, π/3, 0.45π, 0.5π | 0.486, 0.476, 0.502, 0.521, 0.535, 0.509, 0.548 | 1421 |

The quoted error bars are std/√n. Consecutive ratios have lag-1 correlation 0.19–0.26, so the true σ is about 1.3× larger.

**C16 — θ = 0 values: INCONSISTENT.**
- The table's 0.411 (31×23) and the collage title's 0.334 (19×13) are 𝒫_x,𝒫_y-resolved.
- Every θ > 0 entry is ℛ-resolved only.
- The crossover figure's θ = 0 point, "0.386 ± 0.010", is the Poisson constant plotted as if it were data (main2 l.3575). ℛ-resolved processing gives 0.370 on 31×23 and 0.385 on 19×13.

**C17 — "Smooth progression", "locks at 0.531": CORRECT WITH CAVEAT, partly UNSUPPORTED.**
- The progression is not monotone: 20×15 drops from 0.532 to 0.501, and 31×23 from 0.486 to 0.476.
- 41×29 gives 0.522, 0.521, 0.518, 0.517, 0.506 (±0.005) at θ/π = 0.25, 0.33, 0.35, 0.40, 0.45.
- The deficit at 0.45π is reproducible across sizes and remains unexplained.
- The small-r distribution at π/3 follows the GOE surmise.
- COE is plausible for π/4–π/3, but "locks at 0.531" over the whole interval is overstated.

**C18 — Origin of the small-θ jump: MISLEADING.**
- At θ = π/32 on 31×23, half of all ratios come from the melted flat-band fans near 0 and π, where ⟨r⟩ ≈ 0.50–0.53.
- The acoustic bulk window [0.5, π−0.5] has ⟨r⟩ = 0.451 (n = 656).
- So the jump is not mainly due to "avoided crossings of acoustic modes at 0.48% leakage".

**C19 — "~700 new dispersive levels per sector" (m 4370): INCORRECT.** The correct figure is about 357 per sector, about 714 in total.

**C20 — "From Poisson (0.386) to COE (0.486)" (m 4363): INCORRECT label.** 0.486 is the measured value; COE is 0.531.

**C21 — IPR collapse: mean CORRECT; "lower edge raised" INCORRECT.**
- The mean is 1.465–1.53.
- The 5th percentile stays near 1.25 (1.244 at π/3), which is what finite-N random waves predict.
- The site-local reverser 𝒞†𝒥K makes 1.50 the right mean benchmark (see the lead's §L13).

**C22 — COE class, CUE forbidden: class CORRECT; mechanism wording MISLEADING.**
- Each ℛ sector has a reverser with A² = +1 and a commuting antiunitary 𝒫_xK, so β = 1.
- The correct reason is that A² = +1 gives a basis in which U is symmetric. "Constructive interference of time-reversed loops locks the plateau" is not the mechanism.

**C23 — "Reaching the COE plateau proves both charges broken" (m 4406–4412): MISLEADING (overstated).**

**C24 — Level-dynamics figure: MISLEADING presentation.** The "eigenphase trajectories" are hand-written formulas, not computed data, and the figure is not labelled schematic.

**C25 — t_H ~ 2N: CORRECT.**

**C26 — Zero coupling when one charge is conserved: CORRECT WITH CAVEAT.** This holds only between different I_y sectors.

**C27 — Small numbers: CORRECT.** 496 = 279 + 217 for 19×13; L_SW(π/32) = 0.0048.

## Most important problems (ranked)
1. Inconsistent θ = 0 benchmark (different symmetry resolution; 0.386 is not computed data).
2. Small-θ jump is mis-attributed to acoustic modes; about half the ratios come from the cage fans.
3. COE plateau is overstated (41×29: about 0.52; 0.506 at 0.45π). Error bars are about 1.3× too small, and about 1.8× at π/2.
4. "Never produces chaos" is true but unproven. The Liouville-counting argument is invalid; the single-channel 1D reduction is the real proof (N_y+1 sectors).
5. Commensurate rectangles keep exact ±1 states for every θ.
6. The gyrotropic/Coriolis analogy contradicts A² = +1.
7. main.tex slips: 357, not 700, levels; "COE (0.486)"; the IPR lower edge; "proves both charges broken"; the unlabelled schematic.
8. Notation: V₀ undefined in main2; A written with 𝒥 vs P₀; the (1 − e^{−iθ}) leak holds at only half the corners.


---

# Appendix H

## A7 — Routes out of solvability; gauge appendix; advanced diagnostics; supplementary; legacy shift; references (main.tex 2639–2835, 4437–5524)

Scripts are in scratchpad/audit/a7/: qw.py and t1_gauge.py through t8_mult.py. The walk was rebuilt independently.

Conventions: same as main2. Γ = diag(1,1,−1,−1) (defined at line 2354).
Notation gap: the gauge in eq:gauge uses D_{αβ} = diag(e^{−iα/2}, e^{iα/2}, …), while L* uses D(a,b) = diag(e^{ia}, e^{−ia}, …). These are the same family with a = −α/2, but the text never says so.

| id | location | claim | verdict |
|---|---|---|---|
| R1 | 2654–2669 | families are label algebras; solvable ⇔ M^alg = 0 | CORRECT WITH CAVEAT: M^alg = 0 means labels are conserved or routed. That is not by itself a spectrum (e.g. 1D row blocks still have size 2N_x) |
| R2 | 2673–2691 | coin table | CORRECT WITH CAVEAT: "≤ 1/2" for P is exactly 1/2; positivity of L* for B_II and F_p is numerical [estimated] |
| R3 | 2695–2706 | weight sin²θ goes into h₋↔v₋; p+m, q+n odd; 9×7: 79 sectors → 3 components | CORRECT |
| R4 | 2710 | L* = L = ½ sin²θ | CORRECT, even over all diagonal gauges (G2) |
| R5 | 2718–2720 | "no universal leakage threshold exists" | MISLEADING (the appendix only says "not established") |
| R6 | 2735–2741 | C_rot: L_rc = sin²φ; counterexample to leakage as a chaos measure | CORRECT WITH CAVEAT |
| R7/R8 | 2745–2785 | B_II: 5/8, ≤ 1/2; quartets "95%" vs caption "0.93" | CORRECT WITH CAVEAT: different sizes (40×35 vs 31×23), not stated |
| R9 | 2823–2832 | the map "explains precisely why the Grover rotation breaks integrability" | MISLEADING |
| G1 | 4442–4459 | W U_C W† = U_{D̄CD̄} | CORRECT |
| G2 | — | is the two-phase family the full gauge group? | derived below |
| G3 | 4461–4464 | covariance of conserved projectors | CORRECT |
| G4 | 4468–4481 | C′ = D_φ G D_φ: L = 3/8, U_{C′} = W U_G W† | CORRECT |
| G5 | 4483–4493 | definition of L* | CORRECT WITH CAVEAT: covers the diagonal-gauge orbit only |
| G6 | 4497–4511 | exact minimum via F, separate convexity | CORRECT (redone) |
| G7 | 4513–4518 | H⊕H: L = 1/2, L* = 0 | CORRECT |
| G8 | 4522–4531 | compass Fourier gauge | CORRECT |
| G9 | 4535–4547 | four reductions, not exhaustive | CORRECT |
| A1 | 4559–4578 | route leakage; L_q^route = M_q/2 | CORRECT WITH CAVEAT |
| A2 | 4582–4631 | M^alg formula, range, zero condition, GAAC | CORRECT WITH CAVEAT |
| A3 | 4635–4665 | surviving structure; quadratic form | CORRECT |
| A4 | 4669–4689 | common commutant: 216 and 6 | CORRECT |
| A5 | 4693–4716 | uniform/checkerboard subspaces | CORRECT |
| A6 | 4720–4738 | reversing pairs; spectral equivalences | CORRECT |
| A7 | 4742–4766 | κ_ab; overlap formula; no crossover scale | CORRECT WITH CAVEAT |
| A8 | 4770–4803 | wall pre-test | algebra CORRECT; recorded corner phases not recomputed |
| S1 | 4816–4857 | T reduction; eigenvector construction; D₄ label swap | CORRECT |
| S2 | 4861–4873 | U_mov = −𝒬 U_ff 𝒬† | CORRECT |
| S3 | 4877–4906 | D₄ dimensions; 900 E levels; 529 per sector | CORRECT WITH CAVEAT: "900 levels" counts one conjugate branch (1800 on the full circle) |
| S4 | 4910–4924 | real-generator variant | CORRECT; σ_xCσ_x = Cᵀ also holds and is not mentioned |
| S5 | 4926–4974 | C_rot symmetries | CORRECT WITH CAVEAT (see below) |
| S6 | 4976–5102 | supplementary records | those checked reproduce |
| L1–L4 | 5113–5248 | flip-flop shift, 10×6 model, degenerate endpoint, ⟨r⟩ path | CORRECT; L3's circular gap convention is not stated |
| B1 | refs | Atas et al. and Zanardi correct; Konno et al. author list unconfirmed | see below |

## Key derivations

### G1 — gauge identity
- Allowed step: the phase factor is e^{i(αδx+βδy)}.
- Blocked R step: the factor is D_LL·D̄_RR = e^{iα}, the same.
- Hence WSW† = S(I⊗D̄²) and WU_CW† = U_{D̄CD̄}.
- Numerical error ≤ 6e−15 (Haar C on 5×3, 4×4, 6×4).

### G2 — full diagonal gauge group
Condition: a general diagonal W = Σ w_d(r)|r,d⟩⟨r,d| gives W U_C W† = U_{C′} with C′ homogeneous iff, for every nonzero C_de, the quantity w(σ(r,d))·w̄_e(r) is independent of r.

If the support graph of C is connected:
1. w_e(r) = φ(r)·c_e;
2. allowed steps force φ = e^{i(αx+βy)};
3. walls force c_L = e^{iα}c_R and c_D = e^{iβ}c_U.

This leaves 4 real parameters: α, β, an axis phase μ (E = diag(1,1,e^{iμ},e^{iμ})) and a global phase. E commutes with S and only rephases coherent cells, so L_SW is unchanged (change ~1e−16).

**Hence L* over the 2-phase family is the minimum over all diagonal gauges for connected-support coins.**

- The numerical dimension of the solution space is 4 for G, C_G, Haar, B_I and B_II, and 9–10 for H⊕H and P. The extra freedom there is row/column or monomial phases and changes no conclusion.
- Non-diagonal similarities are not covered: L* > 0 excludes only diagonal-gauge images.
- The homogeneous coin conjugations that commute with S are exactly diag(a,a,b,b).

### G4, G6–G8
- **G4:** the W in the text is G1 with α = π/2, β = 0 (error 1e−16). L(C′) = 0.375 = ½ sin²(π/3).
- **G6:**
  - The polynomial F matches direct computation at 2000 random points (error 4e−15).
  - ∂²F/∂u² = 4t ≥ 0 (likewise in v), so the maximum is at a vertex of [0,1]².
  - Vertex values: (0,0) → 2+2t, (1,0) → 2t, (0,1) → 2t, (1,1) → 2.
  - max F = 2+2t, so L* = (1−t)/2 = ½ sin²θ. Grid minima agree.
- **G7:** H is again a Hadamard in (h₊,h₋), so L = 1/2. The gauge at a = π/4 gives (iI+σ_x)/√2 per block, which is diagonal in the coherent basis.
- **G8:** the coherent form of DF_cD is [[0,i],[i,0]]⊕(−1)⊕(i), exactly. W U_F W† = U_{DF_cD} with error 0.

### R3
- f_p has reflection parity (−1)^p and g_m has (−1)^{m+1}, so overlaps require p+m odd. Overlaps with p+m even are < 1e−14.
- 9×7 with C_G(π/3) has 3 components:
  - K₀₀ (dimension 2);
  - odd R-parity (40 sectors, 126 states);
  - even R-parity minus K₀₀ (38 sectors, 124 states).
- Grover leaves all 79 sectors isolated.
- The same 3 components appear for any θ > 0, for B_I, and on 6×4 and 5×5. **So the graph test does not distinguish C_G from B_I.**

### R5 — leakage threshold
The conclusion is defensible with a scaling argument the text does not give [estimated]:
- coupling between nearby modes is O(1): ⟨f_p,g_m⟩ ≈ (4/π)m/(m²−p²);
- level spacing within a sector ~1/N;
- so θ_c ∝ 1/N, and the leakage at crossover ~N⁻² → 0.
- In addition, Grover's flat ±1 eigenspaces mix at any θ > 0 by degenerate perturbation theory.

Suggested wording: "no size-independent threshold is expected or found."

### R9
The map shows loss of the standing-wave reduction and its diagonal-gauge images, not loss of integrability. The chapter itself concedes other structures may exist (2646–2649).

### A1/A2
- Zero route leakage ⇔ U P_a U† = P_{π(a)}. Proved by saturating ‖P_{π(a)} U P_a‖² ≤ r_a.
- K = W/√(rr): the two forms agree (0.533903).
- Range [0,1]: no proof is given in the text. Supplied: K√r = √r, so ‖K‖²_F ≥ 1.
- Basis algebra: (D − Σ|U_ij|⁴)/(D−1) = 0 iff U is monomial.
- **Caveat:** M_q^alg = M_q(2−M_q) and L_q^route = M_q/2 hold for the full walk only for q₁, which commutes with the shift. For B_I with q₃, the coin-level M_q = 0 but the full-walk 4p(1−p) = 0.826 on 4×3, consistent with L_{q₃} = 7/24.
- The GAAC relation is right under Zanardi's definition (checked from memory).

### A3–A6
- **A3:** if Kz = μz with |μ| = 1, then (1−E)ΦQ_z = 0. The quadratic form ‖[U,Q(q)]‖² = 2qᵀ[diag(r) − (W+Wᵀ)/2]q checks (36.787, computed three ways).
- **A4:** dim B_S on 4×3 = 2·7² + 6·3² + 4·4² = 216 (SVD agrees). dim Z_{S,C_G(π/3)} = 6.
- **A5:**
  - S = +1 on u⊗{h₊,v₊} and S = −1 on χ⊗{h₋,v₋}.
  - The restricted walk has eigenvalues {±1, e^{±iθ}}.
  - χ⊗h₋ is spread over several terminal singletons.
- **A6:**
  - A = 𝒞†PK reverses U iff σCσ = Cᵀ, with A² = I.
  - Verified for the real variant (P_x𝒥 and P_y𝒥), C_rot (𝒥 only) and C_G (𝒥 and ℛ𝒥).
  - spec U_C = spec U_{JCᵀJ} and U_{C̄} = conj(U_C) hold exactly.

### A7
The exact overlap is (1/L)[csc(π(m+p)/2L) + csc(π(m−p)/2L)]. The asymptotic formula is fine for p ≥ 1 but off by a factor √2 at p = 0 (exact 0.300 vs formula 0.424 at m = 3).

### S1/S2
- T = (Adj + diag(missing))/4 exactly. μ_mn is correct to 1e−15.
- φ = 𝒬(Af − λS_ff Af) satisfies U_Gφ = −λφ.
- U_mov + 𝒬U_ff𝒬† = 0 exactly, so the multiplicities N+N_x+N_y and N−N_x−N_y+2 are swapped between the moving and flip-flop shifts.
- D₄ label swap (A1↔B1, A2↔B2, E→E): confirmed. The B1 naming convention (axis reflections = σ_v) should be stated.

### S3
900 unordered {m,n} with m+n odd means 900 levels on one conjugate branch. For modified Grover, [C,τ] = [C,J] = 0, and the traces of ℛ, Σ and ℛΣ are all 0, so each sector has dimension 529 on 23×23.

### S5 — C_rot
- L_rc = sin²φ. JCJ = Cᵀ (requires [B_η,P] = 0, which holds). ΓC̄Γ = C.
- L*(B_η) = 1/2 exactly: the forbidden cell has |i cos η sin 2a − sin η|² ≥ 1/2.
- Anticommuting operator: O = (−1)^{x+y} ℛ_pos ⊗ J diag(1,−1,1,−1). Combined with the commuting antiunitary, it gives φ ↔ π−φ inside the half circle. So the half circle contains two mirror copies and only a quarter circle is independent. This halves the effective sample size; the mean is unaffected.

### S6, L1–L4
- **S6:** the ±1 multiplicities at θ = π/3 (1, 13, 29, 42) reproduce exactly. The aspect-ratio mean (0.5318) and the Haar pooled mean (0.5291) are right. The flux is genuine, not a pure gauge (by G2).
- **L1–L4:**
  - S_ff² = I; S_Ω = 𝒥 S_ff; Tr S_ff = 32; A_ff = S_ff K.
  - At λ = 0: 32 distinct phases, with multiplicities 6 (20 phases) and 10 (12 phases).
  - Gap counts: 208 zero gaps, 176 undefined ratios, 64 zero ratios. The circular convention is implied but not stated.
  - The ⟨r⟩ path reproduces to six decimals with the circular full-spectrum convention: 0.297632, 0.361190, 0.445458, 0.483131, 0.531890.

### B1 — references
- Atas et al., PRL 110, 084101 (2013): correct attribution for 0.3863 / 0.5307 / 0.5996.
- Zanardi papers: consistent with the auditor's knowledge.
- Higuchi–Segawa–Suzuki, arXiv:1506.06457: plausible but unverified.
- Konno–Sato–Segawa–Shikano: author list and pages unconfirmed; worth checking.

## Most important problems (ranked)
1. **R9/R5 overstate:** the lesson's "explains why the rotation breaks integrability" and "no universal leakage threshold exists".
2. **G2:** the full diagonal gauge group has 4 parameters, not 2. This is harmless and actually strengthens L*, but non-diagonal similarities are not covered.
3. **A1/A2:** the binary-group formulas are valid for the full walk only for q₁.
4. **Numerical minima used as exclusions:** positivity of L* for B_II and F_p is numerical only.
5. **C_rot:** mirror-duplicated half circle (affects error bars).
6. **Quartet fraction:** 95% vs 0.93 come from different sizes.
7. **Minor:** "900 levels"; √2 error at p = 0; unstated gap convention; D₄ naming; D_{αβ} vs D(a,b); Konno reference.
