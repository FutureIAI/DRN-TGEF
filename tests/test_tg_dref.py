import unittest

import numpy as np

from dual_route_normality.contracts import ScoreBundle, SensorTopology
from dual_route_normality.tg_dref import fuse_tg_dref


def make_bundle() -> ScoreBundle:
    return ScoreBundle.create(
        data_evidence=[1.0, 4.0],
        physical_specificity=[3.0, 0.0],
        physical_innovation=[3.0, 1.0],
    )


class TGDREFTests(unittest.TestCase):
    def test_single_group_disables_physical_rescue(self) -> None:
        result = fuse_tg_dref(
            make_bundle(), SensorTopology.from_sequence([0, 0, 0])
        )
        np.testing.assert_allclose(result.consensus, [2.0, 4.0])
        np.testing.assert_allclose(result.score, [2.0, 4.0])
        self.assertEqual(result.topology_gate, 0.0)

    def test_multiple_groups_enable_physical_rescue(self) -> None:
        result = fuse_tg_dref(
            make_bundle(), SensorTopology.from_sequence([0, 0, 1])
        )
        np.testing.assert_allclose(result.score, [3.0, 4.0])
        self.assertEqual(result.topology_gate, 1.0)


if __name__ == "__main__":
    unittest.main()
