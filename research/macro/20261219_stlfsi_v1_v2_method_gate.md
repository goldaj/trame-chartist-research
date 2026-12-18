# St. Louis Fed stress index: can a historical series cross the 2020 construction break?

Source audit, no BTC fit. Historical methods only: [March 26 2020 introduction of version 2](https://www.stlouisfed.org/on-the-economy/2020/march/financial-stress-index-version-2), plus [November 2022 version-4 methodology notice](https://fred.stlouisfed.org/blog/2022/11/the-st-louis-feds-financial-stress-index-version-4/) for exclusion of retrospectively constructed series. Do not fetch any observations or vintages after 2021.

Freeze the ALFRED CSV fixture to STLFSI original and STLFSI2 at vintage 2020-03-26, with date bounds 2019-10-01 through the vintage date, and STLFSI2 vintage 2020-04-02 for adjacent-vintage comparison. Require exact version headers, reject out-of-scope dates, and pair by original weekly date. Compare count of numeric value differences, zero-crossing sign changes and adjacent weekly direction changes across method and across vintages. Do not disclose raw values. If an endpoint is unavailable or the original is already archived under a different vintage timestamp, note that without substitution. A post-release snapshot cannot be used to rewrite the inputs available before rollout. No comparisons to modern index values, no reference scoring, no reserve access.

## Outcome

Protocol commit `64045b6e9ad2d77def43ba7185d7426c12cff10d`. All three requests returned the exact named version headers and no dates outside bounds. On the common March 26 vintage, the original contains 24 observations (through March 13); version 2 contains 25 (through March 20). Its April 2 vintage contains 26 (through March 27).

| Exact-date paired snapshots | Different levels | Different sign across zero | Different adjacent weekly change direction |
|---|---:|---:|---:|
| Original → version 2, both as of March 26 | 24/24 | 4/24 | 2/23 |
| Version 2, March 26 → April 2 | 24/25 | 0/25 | 0/24 |

Changing the construction affects more than level: the sign flips observed across versions would alter a stressed/not-stressed token. A one-week version-2 revision did not reverse level or change directions in this small fixture, but did change 24 levels. The original snapshot stops before March 20 while the replacement includes it. Do not treat the latest version as the historical input, splice on observation dates, or let version-2 historical re-estimates enter forecasts before March 26. The context for v3/v4 comes from provider methodology only; those data were not downloaded.

Reproduce from the [ALFRED CSV endpoint](https://alfred.stlouisfed.org/graph/alfredgraph.csv) using the exact date choices in the protocol, query keys `id, vintage_date, cosd, coed`. SHA-256 in request order: `af6bc3e0c1b513ba829cd75e8d7ef9454b7de58cd10eb0e101ef97177f0043e4`, `029e90b53e1f8cc58c00610be5615b9466951cc5d58eaac392d1628d21f4e874`, `02c37f26c9bf9d88b09053bf87d2a23dfd4316747b8d306f3de45d044a154fb5`. No raw values, BTC scoring, or reserve access.
