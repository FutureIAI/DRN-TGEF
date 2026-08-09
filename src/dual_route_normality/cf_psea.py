"""Public interface for CF-PSEA physical-structural evidence assessment.

The operator bank, expert-rule assets, and calibration kernel are intentionally
outside the approved interface-level release boundary.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class CFPSEAState:
    """Opaque frozen physical-reference state."""

    schema_version: str
    metadata: Mapping[str, Any]


@dataclass(frozen=True)
class CFPSEAOutput:
    """Physical evidence required by TG-DREF."""

    specificity: NDArray[np.float64]
    innovation: NDArray[np.float64]


class CFPSEA(Protocol):
    """Interface implemented by an approved CF-PSEA release kernel."""

    def fit_normal(self, train_normal: NDArray[np.float32]) -> CFPSEAState:
        """Fit the frozen physical reference using training-normal samples."""

    def score(
        self, samples: NDArray[np.float32], state: CFPSEAState
    ) -> CFPSEAOutput:
        """Return aligned physical-specificity and innovation evidence."""
