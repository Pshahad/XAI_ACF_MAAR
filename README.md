# Explainable ACF-Based Drift Diagnosis for Data Stream Analysis

An explainable diagnostic framework that transforms opaque sequential
change-point detection signals into human-readable structural drift
reports using autocorrelation function (ACF) profile decomposition.

## Overview

This framework builds upon ACF-based sequential monitoring to provide
three explainability mechanisms for detected structural changes in
non-stationary data streams:

1. **Lag Importance Decomposition** — Quantifies each lag's contribution
   to a detected structural change using per-lag chi-squared significance
   testing, identifying precisely where in the temporal dependency
   structure the shift occurred.

2. **Structural Change Taxonomy** — Automatically classifies detected
   drifts into interpretable categories: periodicity shift, memory
   contraction/expansion, dominant lag migration, correlation collapse,
   and correlation emergence.

3. **Natural Language Diagnostic Reports** — Synthesises lag-level
   diagnostics and taxonomic classifications into concise, actionable
   summaries for process operators and domain analysts.

## Datasets

The framework is evaluated on three publicly available energy datasets:

| Dataset   | Instances   | Features | Frequency | Source |
|-----------|-------------|----------|-----------|--------|
| Household | 2,075,259   | 7        | 1 min     | [UCI](https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption) |
| Tetouan   | 52,417      | 9        | 10 min    | [UCI](https://archive.ics.uci.edu/dataset/849/power+consumption+of+tetouan+city) |
| Elec2     | 45,312      | 8        | 30 min    | [UCI](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014) |

## Requirements

- Python 3.10+
- NumPy
- SciPy
- scikit-learn
- PyCaret

## Installation

```bash
git clone https://github.com/yourusername/XAI-ACF-Drift-Diagnosis.git
cd XAI-ACF-Drift-Diagnosis
pip install -r requirements.txt
```

## Citation

If you use this framework in your research, please cite:
