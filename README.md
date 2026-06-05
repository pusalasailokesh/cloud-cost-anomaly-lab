# Cloud Cost Anomaly Lab

Cloud Cost Anomaly Lab is a Python utility that finds unusual spend changes in daily cloud cost exports and explains which service contributed most to the spike.

The goal is not to replace a billing console. The goal is to make cost signals easy to test, reason about, and automate.

## Capabilities

- Reads a simple CSV cost export
- Builds a rolling baseline per service
- Flags spend spikes with severity levels
- Explains the dominant service contribution for each anomalous day
- Ships with sample data and unit tests

## Quick Start

```bash
python -m cost_anomaly_lab.cli data/sample_costs.csv --window 5 --threshold 2.0
```

## Input Format

```csv
date,service,cost
2024-05-01,S3,18.42
2024-05-01,Lambda,4.12
```

## Design Notes

This project uses a rolling baseline instead of a hardcoded threshold because cloud spend is contextual. A 40 dollar Glue job can be normal for one workload and suspicious for another. The detector compares a service against its own recent behavior.

## Run Tests

```bash
python -m unittest discover -s tests
```

