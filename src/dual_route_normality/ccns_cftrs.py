"""Public interface for the CCNS-CFTRS data route.

The exact fitting and scoring kernel is intentionally outside the approved
interface-level release boundary.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class CCNSCFTRSState:
    """Opaque frozen normal-reference state."""

    schema_version: str
    metadata: Mapping[str, Any]


class CCNSCFTRS(Protocol):
    """Interface implemented by an approved CCNS-CFTRS release kernel."""

    def fit_normal(self, train_normal: NDArray[np.float32]) -> CCNSCFTRSState:
        """Fit the frozen data reference using training-normal samples only."""

    def score(
        self, samples: NDArray[np.float32], state: CCNSCFTRSState
    ) -> NDArray[np.float64]:
        """Return one non-negative data evidence score per sample."""
