import unittest

from cost_anomaly_lab.anomaly import CostRow, detect_anomalies


class CostAnomalyTest(unittest.TestCase):
    def test_detects_spike_after_stable_baseline(self):
        rows = [
            CostRow("2024-01-01", "Glue", 10),
            CostRow("2024-01-02", "Glue", 11),
            CostRow("2024-01-03", "Glue", 10),
            CostRow("2024-01-04", "Glue", 12),
            CostRow("2024-01-05", "Glue", 60),
        ]

        anomalies = detect_anomalies(rows, window=4, threshold=2.0)

        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0].service, "Glue")
        self.assertGreater(anomalies[0].score, 2.0)

    def test_ignores_normal_variation(self):
        rows = [
            CostRow("2024-01-01", "S3", 20),
            CostRow("2024-01-02", "S3", 21),
            CostRow("2024-01-03", "S3", 19),
            CostRow("2024-01-04", "S3", 20),
            CostRow("2024-01-05", "S3", 21),
        ]

        self.assertEqual(detect_anomalies(rows), [])


if __name__ == "__main__":
    unittest.main()

