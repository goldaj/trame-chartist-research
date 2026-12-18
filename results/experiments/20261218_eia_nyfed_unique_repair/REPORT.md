# EIA + NY Fed: more covered dates, not a calendar-specific edge

[Protocol frozen](PROTOCOL.md) at `feb62c0093eca6a6d8b4dc8a58494c5f4f44477a`. Same 17,520 H+1 and 731 J+1 BTC 2020/21 origins and references as the parent diagnostics. A perfect-edit ceiling shows what an oracle could reach by repairing all reference misses within the footprint, with no new errors.

| Horizon | Baseline | EIA only | Union | Union with NY Fed shifted −7 days | Union with NY Fed shifted −14 days |
|---|---:|---:|---:|---:|---:|
| H+1 | 55.308% | 56.985% | 58.381% | 58.396% | 58.347% |
| J+1 | 56.317% | 61.731% | 64.789% | 65.543% | 64.943% |

- **H+1:** footprints don't overlap. The NY Fed calendar adds 516 origins and 245 possible repairs to EIA's 630 origins and 293 possible repairs. Even with all 538 corrections, the joint fixed windows cannot reach 60%.
- **J+1:** they overlap on 14 origins and seven possible repairs; NY Fed adds 58 unique origins with 22 possible repairs. The −7-day and −14-day controls each add the same 58 origins, but contain 28 and 24 possible repairs respectively. The observed dates do not concentrate more repairs than these equally sized displaced calendars.
- Drop the combined fixed-window candidate as a directional research priority. This does not exclude using a properly timestamped economic variable in a future separately designed test. The releases' historical exact receipt times remain unverified.

Reproduction: `python run.py hourly.npz daily.npz spring20.json autumn20.json spring21.json late21.json`. [NY Fed fixtures](../../../research/macro/20261218_nyfed_treasury_operations_clock.md); [EIA fixture](../20261218_eia_wpsr_edit_capacity/run.py). Two runs gave byte-identical [aggregates](output.json). SHA-256 source `7bc21c5e06853b64af355e89e7e83f1139a395d334addafa51629375ab651bbe`; output `8f648545eda7439a421ba843232ccb2060f971395e24bea8648c2a3613aef86b`. No fitting, no 2022–26 reserve, no trading.
