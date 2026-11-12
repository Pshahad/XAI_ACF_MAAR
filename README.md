# Intrinsically Interpretable Structural Drift Diagnosis for Non-Stationary Data Streams

Code and data for the manuscript

> **Intrinsically Interpretable Structural Drift Diagnosis for Non-Stationary Data Streams: An Autocorrelation Decomposition Approach**
> Shahad Palathingal and Ebin Deni Raj
> FACTS-H Lab, Department of Computer Science and Engineering, Indian Institute of Information Technology Kottayam, Kerala, India
> *Quality and Reliability Engineering International* — under review (manuscript QRE-26-02608, first revision)

**This release (`v1.1-qre-r1`) matches the revised manuscript.** One notebook reproduces every table and figure. Earlier versions of this repository described a different, earlier paper; they are superseded.

---

## What the method does

A drift detector usually reports *that* a stream has changed. This framework also reports *what* changed in the stream's temporal dependence:

1. **Detection.** Compare the autocorrelation (ACF) profiles of consecutive windows with the squared distance $D^2_{\mathrm{ACF}}$, and flag a drift when it exceeds a threshold calibrated on the stream's own last $H = 30$ boundaries (median + $z$ × robust s.d. of $\log D^2_{\mathrm{ACF}}$).
2. **Lag attribution.** Decompose $D^2_{\mathrm{ACF}}$ exactly into per-lag contributions $\Delta_k$, normalised to $\omega_k$, with signed changes $d_k$ and a set $\mathcal{K}^*$ of lags whose change is unusually large for this stream.
3. **Structural diagnosis.** Assign one of six types from the shapes of the two ACF profiles: periodicity shift, memory contraction, memory expansion, dominant lag migration, correlation collapse, correlation emergence. A fixed priority order selects the primary type. $\omega$ and $\mathcal{K}^*$ explain the type; they do not decide it.
4. **Report.** Write a deterministic plain-language report from these quantities. No language model is used.

---

## Quick start (Google Colab)

1. Open `notebooks/XAI_ACF_MAAR_QREI.ipynb` in Colab.
2. Prepare the Household data (see [Data](#data)) and set `HOUSEHOLD_PATH` in Cell 1, or set the environment variable `XAI_DATA_PATH`.
3. **Runtime → Run all.** A full run takes about 15–20 minutes on a Colab CPU. The variance-matched experiment (Cell R1) takes about 8 minutes of this.

Results are written as CSV files and PDF figures to the folder `OUT_DIR` set in Cell 1.

---

## Repository structure

```
XAI_ACF_MAAR/
├── notebooks/
│   └── XAI_ACF_MAAR_QREI.ipynb      # full pipeline; reproduces every table and figure
├── scripts/
│   └── prepare_household.py         # builds the Household input file from the UCI download
├── Datasets/
│   ├── Elect2.csv                   # Elec2 (used: nswdemand column)
│   └── Tetouan_Powerconsumption.csv # not used in this manuscript
├── results/                         # CSV tables and PDF figures from the released run
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Where each result comes from

Table and figure numbers refer to the **revised** manuscript.

| Manuscript | Notebook cell | Content |
|---|---|---|
| Table 3 | Cell 6 | Development sweep (12 rule variants, seeds 0–6) |
| Table 4 | Cell 7 | Detection rate and false-alarm rate per generator |
| Table 5 | Cell R6 | Detector behaviour on long no-change streams |
| Table 6 | Cell R1 | Variance-matched controls; mean, variance and KS baselines |
| Table 7, Figure 2 | Cell 8 | Per-category classification accuracy; confusion matrix |
| Table 8 | Cell R3 | End-to-end diagnosis (detected and correctly typed) |
| Table 9 | Cells 11, R8, R2 | Ablation, scored like-for-like |
| Figure 3 | Cell R2 | Ablation figure |
| Table 10 | Cell R2 | Probe of the type information in profiles, $\omega$, $d$ and $\mathcal{K}^*$ |
| Table 11 | Cell 18 | Computational cost |
| Table 12 | Cell 13 | Streaming runs on Household and Elec2 |
| Table 13 | Cell 14 | Diagnosed categories of the real-stream alerts |
| Table 14 | Cell 15 | Calendar check (weekday–weekend transitions) |
| Figure 1 | Cell 9 | Characteristic ACF signatures of the six types |
| Figure 4 | Cell 16 | Household alert timeline |
| Figure 5 | Cell 17 | Representative diagnostic reports |
| Section 4.6 | Cell 10 | Lag identification |
| Section 4.10 | Cells R7, R7b | Degenerate (constant) windows audit |

Tables 1 and 2 contain no computed results. Cell 19 prints a summary of the headline numbers.

---

## Key results (held-out synthetic benchmark, seven seeds)

| Result | Value |
|---|---|
| False-alarm rate (nominal 5%) | 5.4% (3.4–6.9% across generator families) |
| Detection rate, all change types | 0.76 (memory contraction 0.15, memory expansion 0.41; other types 0.99–1.00) |
| Taxonomy macro-F1, every event classified | 0.89 ± 0.01 |
| End-to-end macro-F1, detected **and** correctly typed | 0.72 ± 0.02 |
| Detection with variance matched: ACF / mean / variance / KS | 0.76 / 0.05 / 0.04 / 0.12 |
| Diagnosis cost, amortised at the Household drift rate | 6.1% of base monitoring (Colab CPU; absolute times vary by machine) |

On the real streams, the monitor flags 70 of 1,409 Household day boundaries (5.0%) and 2 of 103 Elec2 week boundaries (1.9%). A calendar check does not show that the alerts track weekday–weekend transitions (Fisher p = 0.23), so the real-stream study shows calibrated operation, not validated diagnoses. See the Limitations section of the manuscript.

---

## Fixed parameters

| Parameter | Value | Meaning |
|---|---|---|
| `MAX_LAGS` (L) | 60 | Lags monitored |
| `ALPHA` (α) | 0.05 | Detection level; per-lag tests use α/L |
| `H_HIST` (H) | 30 | Boundaries of history for the self-calibrated thresholds |
| `GAMMA` (γ) | 1 | Memory-reach tolerance (lags) |
| `ETA` (η) | 0.5 | Collapse ratio |
| — | 1.85 | Emergence ratio |
| `C_CONSEC` (c) | 3 | Consecutive in-band lags that end the memory reach |
| — | 0.05 | Minimum peak height |
| `N_SYN` (n) | 1440 | Window length for synthetic events |

Development seeds 0–6 were used to choose the rules; held-out seeds 100–106 (and 1100–1106 for no-change controls) are used for every reported result.

---

## Data

| Dataset | Used as | Source |
|---|---|---|
| **Household** | Daily windows of 1,440 one-minute readings of `Global_active_power` (kW), 2006–2010 | UCI Machine Learning Repository, [dataset 235](https://archive.ics.uci.edu/dataset/235) (Hebrail and Berard, 2006) |
| **Elec2** | Weekly windows of 336 half-hourly values of `nswdemand` (normalised to [0, 1]) | Harries (1999), *Splice-2 comparative evaluation: Electricity pricing*; distributed as [OpenML dataset 151](https://www.openml.org/d/151) (45,312 instances). `Datasets/Elect2.csv` keeps the five numeric attributes. |
| Tetouan | Not used in this manuscript | UCI Machine Learning Repository, dataset 849 |

**Preparing Household.** The raw UCI file is too large to store here. Download and unzip it, then run:

```bash
python scripts/prepare_household.py household_power_consumption.txt household_minute.csv
```

Set `HOUSEHOLD_PATH` in Cell 1 (or `XAI_DATA_PATH`) to the output file. Cell 12 should report 1,440 complete days (2006-12-17 → 2010-11-25).

The synthetic benchmark is generated by the notebook (Cell 5); no files are needed.

---

## Requirements

Python 3 with `numpy`, `pandas`, `scipy`, `matplotlib` and `scikit-learn` (see `requirements.txt`). The released run used a standard Google Colab CPU runtime.

---

## Citation

The manuscript is under review. Until it is published, please cite this repository:

```bibtex
@misc{palathingal2026structural,
  author       = {Palathingal, Shahad and Raj, Ebin Deni},
  title        = {Intrinsically Interpretable Structural Drift Diagnosis for Non-Stationary Data Streams:
                  An Autocorrelation Decomposition Approach (code, release v1.1-qre-r1)},
  year         = {2026},
  howpublished = {\url{https://github.com/Pshahad/XAI_ACF_MAAR}},
  note         = {Manuscript under review at Quality and Reliability Engineering International}
}
```

---

## Contact

Shahad Palathingal and Ebin Deni Raj — FACTS-H Lab, Indian Institute of Information Technology Kottayam, Kerala, India. Contact details are given in the manuscript.

## License

MIT License — see [LICENSE](LICENSE).
