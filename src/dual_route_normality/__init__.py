"""Paper-aligned public contracts for dual-route normality modelling."""

from .contracts import DatasetSplitContract, ScoreBundle, SensorTopology
from .tg_dref import TGDREFResult, fuse_tg_dref

__all__ = [
    "DatasetSplitContract",
    "ScoreBundle",
    "SensorTopology",
    "TGDREFResult",
    "fuse_tg_dref",
]

