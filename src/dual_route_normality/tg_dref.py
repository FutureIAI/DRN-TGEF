"""Topology-gated dual-route evidence fusion (TG-DREF)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from .contracts import FloatArray, ScoreBundle, SensorTopology


@dataclass(frozen=True)
class TGDREFResult:
    """Final score and auditable intermediate evidence."""

    score: NDArray[np.float64]
    consensus: NDArray[np.float64]
    gated_physical_innovation: NDArray[np.float64]
    topology_gate: float


def consensus_evidence(bundle: ScoreBundle) -> FloatArray:
    """Compute the non-negative dual-route consensus evidence."""

    product = bundle.data_evidence * (
        bundle.data_evidence + bundle.physical_specificity
    )
    return np.sqrt(np.maximum(product, 0.0))


def fuse_tg_dref(
    bundle: ScoreBundle, topology: SensorTopology
) -> TGDREFResult:
    """Fuse consensus and topology-eligible physical innovation.

    The rescue route is enabled only when at least two predeclared sensor groups
    are available. The final score is the elementwise maximum of the consensus
    evidence and the gated physical innovation.
    """

    gate = float(topology.rescue_enabled)
    consensus = consensus_evidence(bundle)
    gated_innovation = gate * bundle.physical_innovation
    score = np.maximum(consensus, gated_innovation)
    return TGDREFResult(
        score=score,
        consensus=consensus,
        gated_physical_innovation=gated_innovation,
        topology_gate=gate,
    )

