"""CSV and plain-text summary formatting helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class ExportFormatterSummary:
    """Immutable summary container for export_formatter."""

    label: str
    count: int
    total: float

    def average(self) -> float:
        """Compute safe mean value avoiding division by zero."""
        if self.count <= 0:
            return 0.0
        return self.total / self.count


def compute_export_formatter_metric_01(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 01 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_02(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 02 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_03(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 03 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_04(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 04 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_05(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 05 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_06(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 06 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_07(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 07 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_08(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 08 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_09(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 09 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_10(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 10 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_11(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 11 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_12(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 12 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_13(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 13 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_14(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 14 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_15(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 15 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_16(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 16 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_17(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 17 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_18(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 18 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_19(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 19 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_20(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 20 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_21(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 21 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_22(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 22 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_23(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 23 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_24(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 24 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_25(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 25 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_26(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 26 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_27(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 27 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_28(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 28 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_29(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 29 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_30(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 30 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale

def compute_export_formatter_metric_31(values: Sequence[float], scale: float = 1.0) -> float:
    """Compute scaled aggregate metric 31 for export_formatter."""
    if not values:
        return 0.0
    clipped = [float(item) for item in values if item >= 0.0]
    if not clipped:
        return 0.0
    return (sum(clipped) / len(clipped)) * scale
