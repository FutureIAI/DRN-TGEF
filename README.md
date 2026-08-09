# DRN-TGEF

**Dual-Route Normality Modelling and Topology-Gated Evidence Fusion for
Cross-Condition Industrial Anomaly Detection**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-8%20passed-brightgreen.svg)](#tests)
[![License](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Release scope](https://img.shields.io/badge/release-contract--level-orange.svg)](docs/REPRODUCIBILITY_SCOPE.md)

DRN-TGEF is a normal-only framework for cross-condition industrial anomaly
detection. It combines an empirical normality route, a physical-structural
normality route, and a topology-aware evidence fusion rule.

> [!IMPORTANT]
> This repository is an **interface- and fusion-level research release**. It
> provides the paper-aligned software contracts, the executable TG-DREF fusion
> rule, metrics, and data-free tests. The exact CCNS-CFTRS and CF-PSEA numerical
> kernels, expert-rule assets, fitted states, datasets, and private split
> manifests are not included. Consequently, this repository does not by itself
> reproduce the numerical tables in the manuscript.
>
> **Why this is not a full release:** the associated manuscript has not yet
> been formally published. To protect unpublished research contributions, the
> exact route kernels and expert assets are temporarily withheld at this stage.
> The release scope will be reconsidered after publication, subject to a further
> intellectual-property, dataset-license, and third-party-code review; this is
> not an advance commitment to disclose every currently withheld asset.

## Method overview

![Overview of the DRN-TGEF framework](assets/drn_tgef_framework.png)

The framework contains three paper-facing components:

| Component | Role | Public status |
|---|---|---|
| **CCNS-CFTRS** | Models the empirical normal subspace and produces data evidence | Typed public interface; numerical kernel withheld |
| **CF-PSEA** | Models physical-structural normality and produces specificity and innovation evidence | Typed public interface; numerical kernel and expert assets withheld |
| **TG-DREF** | Combines the two routes under a predeclared sensor-topology gate | Executable reference implementation included |

For aligned non-negative evidence vectors, TG-DREF first forms consensus
evidence

```text
consensus = sqrt(data_evidence * (data_evidence + physical_specificity))
```

and then applies topology-gated physical rescue:

```text
score = max(consensus, topology_gate * physical_innovation)
```

The topology gate is enabled only when the declared sensor topology contains
at least two mechanically distinguishable sensor groups.

![Topology-gated dual-route evidence fusion](assets/tg_dref_fusion.png)

## What is included

- Typed contracts for normal-only fitting and aligned evidence scoring.
- The paper-disclosed TG-DREF fusion implementation.
- A composition interface for approved route implementations.
- AUROC, AUPR, and best-F1 evaluation helpers.
- A synthetic quick-start example and CPU-only unit tests.
- Non-sensitive protocol metadata and documentation.

The detailed inclusion and exclusion boundary is documented in
[docs/IP_BOUNDARY.md](docs/IP_BOUNDARY.md).

## Installation

Clone the repository and install it in an isolated Python environment:

```bash
git clone https://github.com/FutureIAI/DRN-TGEF.git
cd DRN-TGEF
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[evaluation]"
```

Python 3.10 or newer is required. NumPy is the only runtime dependency;
scikit-learn is optional and used by the evaluation helpers.

## Quick start

The following example evaluates the disclosed fusion rule on synthetic
evidence. It does not access project data or withheld route implementations.

```python
from dual_route_normality import ScoreBundle, SensorTopology, fuse_tg_dref

evidence = ScoreBundle.create(
    data_evidence=[0.20, 0.80, 1.10],
    physical_specificity=[0.10, 0.50, 0.30],
    physical_innovation=[0.15, 1.20, 0.60],
)

topology = SensorTopology.from_sequence([0, 0, 1])
result = fuse_tg_dref(evidence, topology)

print(result.score)
print(result.topology_gate)
```

Or run the packaged example:

```bash
python examples/fusion_quickstart.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests are deterministic, CPU-only, and data-free. They cover score
validation, split constraints, the single-group topology gate, and multi-group
physical rescue.

## Data and evaluation policy

No raw data are redistributed. Users must obtain datasets from their original
providers and comply with the corresponding licenses. Public preparation code
must keep normal-reference fitting separate from evaluation and accept dataset
locations through configuration rather than embedded paths.

The software contracts assume:

1. normal references are fitted using training-normal samples only;
2. evidence vectors are finite, non-negative, one-dimensional, and aligned;
3. sensor groups are declared before evaluation;
4. unseen conditions do not overlap the training-condition set.

See [docs/DATA_PREPARATION.md](docs/DATA_PREPARATION.md) and
[configs/example_protocol.yaml](configs/example_protocol.yaml) for the public
protocol skeleton.

## Repository layout

```text
assets/                         manuscript overview figures
configs/                        non-sensitive protocol example
docs/                           scope, terminology, and data boundaries
examples/fusion_quickstart.py   synthetic TG-DREF example
src/dual_route_normality/       public package
tests/                          data-free unit tests
```

## Reproducibility and responsible use

This release supports contract-level verification, not full numerical
reproduction. Do not treat the synthetic example as an experimental result or
infer undisclosed implementation details from the public interfaces. The
manuscript citation will be added after publication; until then, cite this
repository using [CITATION.cff](CITATION.cff).

## License and security

Code and documentation in this repository are licensed under the
[Apache License 2.0](LICENSE). This license applies only to files included in
this repository and does not grant access to withheld datasets, trained states,
expert assets, or unpublished implementations.

Please report suspected credential, private-path, or proprietary-asset
exposure according to [SECURITY.md](SECURITY.md).
