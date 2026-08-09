"""Composition interface for the paper's dual-route detector."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from .ccns_cftrs import CCNSCFTRS, CCNSCFTRSState
from .cf_psea import CFPSEA, CFPSEAState
from .contracts import ScoreBundle, SensorTopology
from .tg_dref import TGDREFResult, fuse_tg_dref


@dataclass(frozen=True)
class DualRouteState:
    data_state: CCNSCFTRSState
    physical_state: CFPSEAState


class DualRouteDetector:
    """Compose approved route implementations under the TG-DREF contract."""

    def __init__(
        self,
        *,
        data_route: CCNSCFTRS,
        physical_route: CFPSEA,
        topology: SensorTopology,
    ) -> None:
        self.data_route = data_route
        self.physical_route = physical_route
        self.topology = topology

    def fit_normal(self, train_normal: NDArray[np.float32]) -> DualRouteState:
        return DualRouteState(
            data_state=self.data_route.fit_normal(train_normal),
            physical_state=self.physical_route.fit_normal(train_normal),
        )

    def score(
        self, samples: NDArray[np.float32], state: DualRouteState
    ) -> TGDREFResult:
        physical = self.physical_route.score(samples, state.physical_state)
        bundle = ScoreBundle.create(
            data_evidence=self.data_route.score(samples, state.data_state),
            physical_specificity=physical.specificity,
            physical_innovation=physical.innovation,
        )
        return fuse_tg_dref(bundle, self.topology)

