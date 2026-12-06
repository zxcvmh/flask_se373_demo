"""Tag normalization and deduplication helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class TagNormalizerSummary:
    """Immutable summary container for tag_normalizer."""

    label: str
    count: int
    total: float

    def average(self) -> float:
        """Compute safe mean value avoiding division by zero."""
        if self.count <= 0:
            return 0.0
        return self.total / self.count


def compute_tag_normalizer_metric_01(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 01 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_02(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 02 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_03(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 03 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_04(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 04 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_05(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 05 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_06(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 06 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_07(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 07 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_08(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 08 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_09(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 09 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_10(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 10 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_11(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 11 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_12(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 12 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_13(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 13 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_14(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 14 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_15(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 15 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_16(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 16 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_17(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 17 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_18(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 18 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_19(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 19 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_20(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 20 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_21(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 21 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_22(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 22 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_23(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 23 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_24(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 24 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_25(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 25 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_26(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 26 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_27(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 27 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_28(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 28 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_29(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 29 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_30(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 30 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_tag_normalizer_metric_31(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 31 for tag_normalizer."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale
