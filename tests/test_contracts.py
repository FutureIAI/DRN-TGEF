import unittest

import numpy as np

from dual_route_normality.contracts import (
    DatasetSplitContract,
    ScoreBundle,
    SensorTopology,
)


class ContractTests(unittest.TestCase):
    def test_topology_gate_requires_two_groups(self) -> None:
        self.assertFalse(SensorTopology.from_sequence([0, 0, 0]).rescue_enabled)
        self.assertTrue(SensorTopology.from_sequence([0, 0, 1]).rescue_enabled)

    def test_score_bundle_rejects_misaligned_vectors(self) -> None:
        with self.assertRaisesRegex(ValueError, "same shape"):
            ScoreBundle.create(
                data_evidence=[1.0, 2.0],
                physical_specificity=[0.5],
                physical_innovation=[0.1, 0.2],
            )

    def test_split_contract_rejects_unseen_overlap(self) -> None:
        contract = DatasetSplitContract(
            train_conditions=("c0",),
            seen_conditions=("c0",),
            unseen_conditions=("c0",),
        )
        with self.assertRaisesRegex(ValueError, "disjoint"):
            contract.validate()

    def test_split_contract_rejects_seen_outside_training(self) -> None:
        contract = DatasetSplitContract(
            train_conditions=("c0",),
            seen_conditions=("c1",),
            unseen_conditions=("c2",),
        )
        with self.assertRaisesRegex(ValueError, "subset"):
            contract.validate()

    def test_split_contract_accepts_paper_relation(self) -> None:
        DatasetSplitContract(
            train_conditions=("c0", "c1"),
            seen_conditions=("c0", "c1"),
            unseen_conditions=("c2",),
        ).validate()

    def test_bundle_arrays_are_float64(self) -> None:
        bundle = ScoreBundle.create(
            data_evidence=np.array([1.0], dtype=np.float32),
            physical_specificity=[0.2],
            physical_innovation=[0.3],
        )
        self.assertEqual(bundle.data_evidence.dtype, np.float64)


if __name__ == "__main__":
    unittest.main()
