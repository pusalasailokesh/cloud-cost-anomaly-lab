from __future__ import annotations

import csv
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path
from statistics import mean, pstdev


@dataclass(frozen=True)
class CostRow:
    date: str
    service: str
    cost: float


@dataclass(frozen=True)
class CostAnomaly:
    date: str
    service: str
    cost: float
    baseline: float
    score: float
    severity: str
    explanation: str


def load_cost_rows(path: str | Path) -> list[CostRow]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return [
            CostRow(date=row["date"], service=row["service"], cost=float(row["cost"]))
            for row in reader
        ]


def severity_for(score: float) -> str:
    if score >= 4:
        return "critical"
    if score >= 3:
        return "high"
    if score >= 2:
        return "medium"
    return "low"


def detect_anomalies(
    rows: list[CostRow], window: int = 5, threshold: float = 2.0
) -> list[CostAnomaly]:
    history: dict[str, deque[float]] = defaultdict(lambda: deque(maxlen=window))
    anomalies: list[CostAnomaly] = []

    for row in sorted(rows, key=lambda item: (item.date, item.service)):
        service_history = history[row.service]
        if len(service_history) >= window:
            baseline = mean(service_history)
            spread = pstdev(service_history) or max(baseline * 0.15, 1.0)
            score = (row.cost - baseline) / spread
            if score >= threshold:
                lift = row.cost - baseline
                anomalies.append(
                    CostAnomaly(
                        date=row.date,
                        service=row.service,
                        cost=round(row.cost, 2),
                        baseline=round(baseline, 2),
                        score=round(score, 2),
                        severity=severity_for(score),
                        explanation=(
                            f"{row.service} increased by ${lift:.2f} above its "
                            f"{len(service_history)} day rolling baseline."
                        ),
                    )
                )
        service_history.append(row.cost)

    return anomalies


def group_by_day(anomalies: list[CostAnomaly]) -> dict[str, list[CostAnomaly]]:
    grouped: dict[str, list[CostAnomaly]] = defaultdict(list)
    for anomaly in anomalies:
        grouped[anomaly.date].append(anomaly)
    return dict(grouped)
