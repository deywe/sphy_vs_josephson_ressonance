# SPHY vs. Josephson Junction (Transmon) — Thermal Resilience & Readout Latency Benchmark

[![License](https://img.shields.io/badge/Research-Black%20Swan%20Research-0f172a)](#)
[![SHA-256 Audited](https://img.shields.io/badge/Provenance-SHA--256%20Verified-10b981)](#cryptographic-auditability)
[![Thermal Sweep](https://img.shields.io/badge/Sweep-15%20mK%20%E2%86%92%20300%20K-06b6d4)](#consolidated-benchmark-results)

This repository hosts the empirical dataset, visualization pipeline, and technical documentation contrasting the thermal stability and readout latency of a superconducting **Josephson Junction (Transmon)** baseline against the deterministic **SPHY Toroidal Phase-Locked Architecture** across a logarithmic thermal sweep from cryogenic conditions ($15\text{ mK}$) to room temperature ($300\text{ K}$).

---

## Repository Structure

```text
sphy_vs_josephson_ressonance/
├── docs/                           # Technical whitepapers and LaTeX/PDF formal reports
├── plot_sphy_vs_josephson.py       # Python visualization script for thermal coherence & leakage curves
├── sphy_vs_josephson_dataset.csv   # 500-point SHA-256 audited telemetry dataset (15 mK -> 300 K)
└── README.md                       # Repository overview, formalism, and reproducibility guide
```

---

## High-Level Mathematical Abstraction

To allow independent black-box verification of the empirical telemetry while protecting proprietary solver internals, the comparative framework is formalized at the operator level across a shared thermal gradient $T \in [0.015\text{ K},\, 300.0\text{ K}]$ driven at clock frequency $f_{\text{clk}} = 2.50\text{ GHz}$.

### 1. Baseline Model: Stochastic Josephson Junction / Transmon
Phase ($\hat{\varphi}$) and Cooper-pair number ($\hat{n}$) dynamics within an anharmonic cosine potential well follow the standard Transmon Hamiltonian:

$$\hat{H}_J = 4E_C \hat{n}^2 - E_J \cos(\hat{\varphi})$$

where $E_C$ denotes the charging energy and $E_J$ denotes the Josephson coupling energy. Under thermal perturbation ($k_B T \gtrsim E_J$), phase confinement degrades, inducing inter-well phase slips, population leakage into the non-computational $|2\rangle$ state, and statistical convergence toward a $50\% / 50\%$ thermal mixture. State estimation requires multi-shot projective sampling ($N_{\text{shots}} = 1024$).

### 2. SPHY Model: Deterministic Toroidal Phase-Locking
Rather than relying on cryogenic energy-gap isolation, the SPHY engine maps input states onto a compact toroidal manifold $\mathcal{T}$ governed by a substrate harmonic coupling invariant $\Gamma_{\text{Si-Cu}}$:

$$\Gamma_{\text{Si-Cu}} = \mathcal{K}(f_{\text{Si}}, f_{\text{Cu}}, f_{\text{clk}}, \Phi) = 29078012.42$$

where $\mathcal{K}$ denotes the spectral coupling functional parameterized by the Silicon-Copper substrate resonances and the golden ratio $\Phi$. State evolution and single-shot readout are governed by a deterministic phase-projection operator $\mathcal{P}_{\Gamma}$ and a continuous phase-locked loop (PLL) attractor functional $\mathcal{A}_{\mathcal{T}}$ over $M = 256$ toroidal nodes:

$$\psi_{\text{out}} = \mathcal{A}_{\mathcal{T}}\Big(\mathcal{P}_{\Gamma}(\theta_{\text{in}}, T),\, \{c_k\}_{k=0}^{M-1}\Big)$$

Because convergence relies on bounded modular phase alignment rather than thermal barrier confinement, readout resolves deterministically in a single pass (*single-shot*) without wavefunction collapse or statistical shot averaging.

---

## Consolidated Benchmark Results

Evaluated across $500$ logarithmically spaced thermal steps at $f_{\text{clk}} = 2.50\text{ GHz}$:

| Evaluated Metric | Josephson Junction (Transmon) | SPHY Toroidal Engine |
| :--- | :--- | :--- |
| **Sampled Thermal Points** | $500$ points | $500$ points |
| **Substrate Coupling Invariant ($\Gamma_{\text{Si-Cu}}$)** | Not applicable | `29078012.42` |
| **Mean Coherence ($15\text{ mK} \rightarrow 300\text{ K}$)** | `20.56%` | `99.9900%` |
| **Readout Protocol (I/O)** | Stochastic ($1024$ *shots*) | Deterministic (*Single-Shot*) |
| **Mean Query Latency** | `1.4522 ms` (`1,452,200 ns`) | `4888.00 ns` (`0.004888 ms`) |
| **State Space Scaling** | Exponential $O(2^N)$ | Linear $O(M)$ |

---

## Requirements & Quickstart

### Python Environment Requirements
To reproduce the comparative charts from `sphy_vs_josephson_dataset.csv`, install the following dependencies (`requirements.txt`):

```text
pandas>=2.0.0
matplotlib>=3.7.0
```

### Running the Visualization Pipeline

```bash
# 1. Clone the repository
git clone https://github.com/deywe/sphy_vs_josephson_ressonance.git
cd sphy_vs_josephson_ressonance

# 2. Install Python dependencies
pip install pandas matplotlib

# 3. Generate the comparative thermal coherence & leakage plot
python3 plot_sphy_vs_josephson.py
```

The script outputs `sphy_vs_josephson_chart.png` directly from the audited CSV dataset.

---

## Cryptographic Auditability

Every row in `sphy_vs_josephson_dataset.csv` includes an individual `row_sha256` digest computed across all telemetry fields prior to export, aggregated into the global benchmark verification signature:

* **Global Dataset SHA-256:**
  ```text
  6e6645878cf48c1185e2064a1cdeff4704e0c26c9d9ff87f85977c38c55ac7fd
  ```
* **Technical Documentation:** Full formal report available inside the [`docs/`](./docs) directory.

---

**Deywe Okabe**  
*Harpia Quantum Deeptech — Black Swan Research*
