"""Run the public TG-DREF contract on synthetic evidence."""

from dual_route_normality import ScoreBundle, SensorTopology, fuse_tg_dref


def main() -> None:
    evidence = ScoreBundle.create(
        data_evidence=[0.20, 0.80, 1.10],
        physical_specificity=[0.10, 0.50, 0.30],
        physical_innovation=[0.15, 1.20, 0.60],
    )
    topology = SensorTopology.from_sequence([0, 0, 1])
    result = fuse_tg_dref(evidence, topology)

    print("topology_gate:", result.topology_gate)
    print("consensus:", result.consensus)
    print("final_score:", result.score)


if __name__ == "__main__":
    main()
