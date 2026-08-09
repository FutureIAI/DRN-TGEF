"""Sample-level evaluation helpers used by the public protocol."""

from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike


def binary_ranking_metrics(labels: ArrayLike, scores: ArrayLike) -> dict[str, Any]:
    """Return AUROC, AUPR, and best F1 for binary sample-level labels."""

    try:
        from sklearn.metrics import (
            average_precision_score,
            precision_recall_curve,
            roc_auc_score,
        )
    except ImportError as error:
        raise RuntimeError(
            "Install the 'evaluation' extra to compute evaluation metrics"
        ) from error

    y_true = np.asarray(labels, dtype=np.int64)
    y_score = np.asarray(scores, dtype=np.float64)
    if y_true.ndim != 1 or y_score.ndim != 1 or y_true.shape != y_score.shape:
        raise ValueError("labels and scores must be aligned one-dimensional arrays")
    if set(np.unique(y_true)) != {0, 1}:
        raise ValueError("labels must contain both binary classes 0 and 1")
    if not np.all(np.isfinite(y_score)):
        raise ValueError("scores contain non-finite values")

    precision, recall, thresholds = precision_recall_curve(y_true, y_score)
    f1 = 2.0 * precision * recall / np.maximum(precision + recall, 1e-12)
    best_index = int(np.nanargmax(f1))
    threshold = float(thresholds[min(best_index, len(thresholds) - 1)])
    return {
        "auc": float(roc_auc_score(y_true, y_score)),
        "aupr": float(average_precision_score(y_true, y_score)),
        "best_f1": float(f1[best_index]),
        "best_threshold": threshold,
    }

