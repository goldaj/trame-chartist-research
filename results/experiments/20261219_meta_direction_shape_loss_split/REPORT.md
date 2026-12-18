# The token predicts shape better while direction gets worse

[Protocol frozen](PROTOCOL.md) at `2aea19a310605a0874edc94e82e51602348f4345`. Metric decomposition only: unchanged source digests, exact fitted tables and same 1,459 development origins as the [token-versus-direction pilot](../20261219_h1_token_vs_direction_objective/REPORT.md). Verified the joint log loss agrees with the parent for every arm and factors exactly on each case as
`−log p(direction, shape) = −log p(direction) − log p(shape | direction)`.

| Arm | Joint loss | Direction loss | Conditional shape loss | Direction Brier |
|---|---:|---:|---:|---:|
| Unconditional | 1.8784 | **0.6934** | 1.1850 | **0.2501** |
| Latest token | **1.8449** | 0.6953 | 1.1496 | 0.2511 |
| Unordered pair | 1.8530 | 0.7042 | **1.1488** | 0.2553 |
| Ordered pair | 1.8666 | 0.7025 | 1.1641 | 0.2545 |

For the best joint-loss arm, the conditional shape component improves by **0.035403 nats per case**, while direction loss **worsens by 0.001968**. The resulting joint improvement, **0.033435**, does not represent incremental directional information. The range-bit marginal improves from **62.71% to 66.96%** for that arm (unordered **68.06%**); close-location predictions remain near 50%. Knowing the actual direction is only for scoring the conditional factor; the real forecast cannot use it.

**Decision:** treat range and direction as separate outputs and require explicit directional improvement against CUT/TWIN early in any future study. Better token top-1 or lower joint loss alone is not a promotion criterion. This is a finite historical diagnostic, not prospective proof of any directional method. Reproduce `python run.py <native_2019_hourly_json_dir> <hourly_bank.npz>`; two [aggregates](output.json) matched. Source SHA-256 `b2c845ad85e80ad1cd8c3439f3680f8299af9e711646cea6dc4f6a2da7ff5988`, output `1a5f22b1049fe88e0eae45dbddb32857b84a1436e9edc54a693d81ec3dd37c2a`. No 2020/21 MONITOR scoring or reserve access.
