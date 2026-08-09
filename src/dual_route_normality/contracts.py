"""Shared, implementation-independent contracts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray


FloatArray = NDArray[np.float64]


def as_score_vector(values: ArrayLike, *, name: str) -> FloatArray:
    """Return a finite, non-negative one-dimensional score vector."""

    array = np.asarray(values, dtype=np.float64)
    if array.ndim != 1:
        raise ValueError(f"{name} must be one-dimensional, got {array.shape}")
    if not np.all(np.isfinite(array)):
        raise ValueError(f"{name} contains non-finite values")
    if np.any(array < 0.0):
        raise ValueError(f"{name} must be non-negative")
    return array


@dataclass(frozen=True)
class SensorTopology:
    """Predeclared sensor groups used by the topology gate."""

    group_ids: tuple[int, ...]

    @classmethod
    def from_sequence(cls, group_ids: Sequence[int]) -> "SensorTopology":
        values = tuple(int(value) for value in group_ids)
        if not values:
            raise ValueError("group_ids must not be empty")
        if any(value < 0 for value in values):
            raise ValueError("group_ids must be non-negative")
        return cls(group_ids=values)

    @property
    def group_count(self) -> int:
        return len(set(self.group_ids))

    @property
    def rescue_enabled(self) -> bool:
        return self.group_count >= 2


@dataclass(frozen=True)
class ScoreBundle:
    """Aligned evidence vectors produced by the two normality routes."""

    data_evidence: FloatArray
    physical_specificity: FloatArray
    physical_innovation: FloatArray

    @classmethod
    def create(
        cls,
        *,
        data_evidence: ArrayLike,
        physical_specificity: ArrayLike,
        physical_innovation: ArrayLike,
    ) -> "ScoreBundle":
        data = as_score_vector(data_evidence, name="data_evidence")
        specificity = as_score_vector(
            physical_specificity, name="physical_specificity"
        )
        innovation = as_score_vector(
            physical_innovation, name="physical_innovation"
        )
        if not (data.shape == specificity.shape == innovation.shape):
            raise ValueError("all evidence vectors must have the same shape")
        return cls(data, specificity, innovation)


@dataclass(frozen=True)
class DatasetSplitContract:
    """File-level protocol declaration; no private paths are stored here."""

    train_conditions: tuple[str, ...]
    seen_conditions: tuple[str, ...]
    unseen_conditions: tuple[str, ...]
    normal_only_fitting: bool = True

    def validate(self) -> None:
        train = set(self.train_conditions)
        seen = set(self.seen_conditions)
        unseen = set(self.unseen_conditions)
        if not self.train_conditions:
            raise ValueError("train_conditions must not be empty")
        if not self.normal_only_fitting:
            raise ValueError("the public protocol requires normal-only fitting")
        if not seen.issubset(train):
            raise ValueError("seen conditions must be a subset of training")
        if unseen & train:
            raise ValueError("unseen conditions must be disjoint from training")
