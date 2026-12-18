# Nearest token strings are tied too often and do not rescue CUT

[Protocol frozen](PROTOCOL.md) at `88f2047acca4f763aa7438249be4ed78f8282751`. Same 733 fit hours from August and 719 DEV hours from September 2019 as the energy test, with original labels and one-hour venue delay. Hamming search uses only August rows with matching baseline direction, fixed K=31, chronological tie-break and 19 wrong-forecast votes to revise a directional forecast.

| Router | September balanced accuracy | Overrides | Repairs / harms | Paired day-block lower gain against CUT |
|---|---:|---:|---:|---:|
| CUT | 54.997% | 0 | 0 / 0 | 0.000 pp |
| Unconditional stratum | 54.997% | 0 | 0 / 0 | 0.000 pp |
| Ordered tokens | 52.931% | 105 | 48 / 57 | −3.569 pp |
| Same token bag | 53.046% | 100 | 46 / 54 | −3.453 pp |
| Rotated query clock | 52.783% | 104 | 47 / 57 | −3.753 pp |

The median number of equally distant historical rows at the last matching distance is **43** for ordered and **52** for bag, larger than K itself. This is diagnostic of a coarse matcher whose choice can depend substantially on the pre-set tie-break; it is not proof that all discrete token similarities lack information. Ordered geometry loses to a bag and to CUT. Stop this particular representation/routing rule; no threshold or alphabet tune on September.

Run `python run.py <archive_dir> <hourly_bank.npz>`. [Aggregates](output.json) matched across two runs; source SHA-256 `111c0e4c77e7e54d0f2d9110947b252b55a318ddfe6746df6e1402232698ef6c`, output `c786cdddc4cb39e0e95081837a843b1c4ae224acf98a33c45ed2a62798fb7459`. No 2020/21 MONITOR scoring or reserve access.
