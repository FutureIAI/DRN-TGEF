# Reproducibility scope

This public package supports contract-level reproducibility only:
imports, score validation, topology gating, TG-DREF fusion, and metric
calculation can be tested without project data.

Numerical reproduction of the manuscript is not supported by this repository
alone because the
CCNS-CFTRS and CF-PSEA kernels, fitted references, dataset adapters, and frozen
split manifests are outside the approved release boundary. This distinction is
stated explicitly in the README and must be preserved in downstream forks and
derived documentation.
