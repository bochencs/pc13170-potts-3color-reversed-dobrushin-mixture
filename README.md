# PC-013170: Deterministic Three-Color Boundary Attainability of the Reversed Dobrushin Mixture in the 3D Potts Model

This repository contains a complete affirmative resolution (**Answer: Yes**) of OpenPhysics Commons problem **PC-013170** (Coquille, *J. Stat. Phys.* 159 (2015), 958–971, `doi:10.1007/s10955-015-1211-3`).

## Main Result

Consider the nearest-neighbour ferromagnetic $q$-state Potts model on $\mathbb{Z}^3$ at zero field for any integer $q \ge 3$ and sufficiently large fixed inverse temperature $\beta \ge \beta_0(q)$.

**Theorem.** The equal mixture $P = \frac{1}{2}(P^{12} + P^{21})$ of the two opposite horizontal Dobrushin Gibbs states is attainable as a weak limit of finite-volume Potts measures along an increasing sequence of finite domains $\Lambda_n \uparrow \mathbb{Z}^3$ with deterministic boundary conditions $\omega_n$ taking values in $\{0\text{ (free)}, 1, 2, 3\}$ (three fixed colors and free sites suffice).

- **Scope & target states:** The construction uses the freedom permitted by Coquille (Definition 1.2) and PC-013170 to choose the shapes of the increasing finite subsets $\Lambda_n \uparrow \mathbb{Z}^3$ (we do not claim attainability if $\Lambda_n$ are constrained to be cubes). The states $P^{12}, P^{21}$ are the standard horizontal Dobrushin states obtained along subsequences of centered cubes, infinite-height square cylinders, or boxes of horizontal radius $b$ and nearer vertical distance $T$ with $T/\log(b+2) \to \infty$.
- **Extension (`CONVEX.md`):** Using one pair of auxiliary boxes per ordered pair, the same construction realizes every finite convex combination of the $q(q-1)$ horizontal Dobrushin states over the same plane and the $q$ pure phases.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper.tex` — Unified typeset manuscript containing the complete proof (`GADGET.md`, `RIM.md`, `MATCH.md`, `WEIGHT.md`) and the finite convex-combination extension (`CONVEX.md`).
- `GADGET.md` — Six-box deterministic three-color + free boundary gadget giving equal maximal weights at opposite central colors $(1, 2)$ and $(2, 1)$ via two symmetric ferromagnetic contact routes.
- `RIM.md` — Perforated two-level rim opening (retaining both central levels over a growing square and alternating single levels at exterior rim columns) with uniform edge-wall comparison bounds based on Chen & Lubetzky (`arXiv:2306.12560`).
- `MATCH.md` — Conversion of wall estimates to spin-window convergence $\nu_{U_n, V_n}^{12} \to P^{12}$ (and $\nu_{U_n, V_n}^{21} \to P^{21}$ by color swap) via FK open-plane conditioning and disagreement coupling.
- `WEIGHT.md` — Direct derivation of the interface probability ratio via modulo-2 gradient constraints separating the full interface from remaining closed bonds.
- `CONVEX.md` — Extension realizing arbitrary convex combinations of all $q(q-1)$ horizontal Dobrushin states and $q$ pure phases.
- `weight_check.py` & `check_output.txt` — Pure standard-library Python exact finite enumeration at $q = 3, p = 4/5$ checking all $65{,}536$ bond patterns ($34{,}815$ separating) and $27{,}040$ exact interface weight identities on a $1 \times 1 \times 3$ box (verified identically on Python 3.9 and Python 3.15).
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized chronological derivation and triple independent-review trace (114 events across 3 sessions).
- `CITATION.cff` & `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Verification

```bash
python3 -I -B weight_check.py
shasum -a 256 -c SHA256SUMS
```
