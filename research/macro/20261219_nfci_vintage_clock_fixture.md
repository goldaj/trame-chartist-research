# Chicago Fed NFCI: fixed pre-2022 vintage and clock fixture

Source qualification only, no BTC fit or use of 2022–26 reserve. Request NFCI **2021-11-24, 2021-12-01 and 2021-12-08** ALFRED vintages, observation starts 2021-10-01 and bounds no later than their respective vintage dates. Compare exactly shared dates and count changed values without publishing rows. Reject endpoints that do not identify their requested vintage, return out-of-scope dates, or collapse to the latest history. Use the [Chicago Fed historical FAQ](https://www.chicagofed.org/-/media/publications/nfci/nfci-faqs-pdf.pdf#page=3) for the habitual scheduled clock (Wednesday 08:30 New York, previous Friday period end), not receipt evidence. Compare this with a date-only fallback at next-day 00:00 UTC, avoiding retrospective use of the observation date itself. If data are unusable, record reason, don't impute or substitute revised series. A later study must verify every release date and test matching stale clocks; nothing here is a predictive claim.

## Outcome

Protocol commit: `a161420755fd9a3d17bd324b4e72c6c712b2fce5`. The first download had no response within the 12-second limit; a subsequent safe retry got all three. Date-qualified ALFRED CSV headers confirmed each vintage and all observations stayed within its requested range. Rows and latest period-ending observations: **8 (November 19)** for November 24, **9 (November 26)** for December 1, **10 (December 3)** for December 8.

| Vintages compared | Shared values revised | Median absolute revision, index unit | Largest absolute revision | Sign switches in shared consecutive-week moves |
|---|---:|---:|---:|---:|
| Nov 24 → Dec 1 | 8/8 | 0.00358 | 0.01791 | 0/7 |
| Nov 24 → Dec 8 | 8/8 | 0.00245 | 0.01908 | 0/7 |
| Dec 1 → Dec 8 | 9/9 | 0.00480 | 0.00912 | 0/8 |

All overlapping **levels** also keep their sign in this small fixture. This does not qualify revised historical levels or prove sign invariance generally. In these three standard-time examples the nominal Wednesday clock is 13:30 UTC, five calendar days after the data's date label. The conservative next UTC day is 10 h 30 later than nominal; that gap distinguishes a practical date-only proxy from a verified minute-level receipt. Neither archive headers nor the habitual schedule independently attest first public arrival. Future use needs release-date qualification and aligned stale-clock controls. No BTC labels, forecasts, or reserve access.

Reproduction: [ALFRED CSV root](https://alfred.stlouisfed.org/graph/alfredgraph.csv); query `id=NFCI&vintage_date=YYYY-MM-DD&cosd=2021-10-01&coed=YYYY-MM-DD` for exactly the three dates above. Compare matching dates using decimal arithmetic, not nearest dates. Raw SHA-256 by date:
- 2021-11-24: `ad52a5b57d03041493b658c331fb2f289a81578ec2f79280e4abaa810580da78`
- 2021-12-01: `bae58a8fd5c73dccff30e3e25e295738ffacde67e9868178209d6f5a968d0722`
- 2021-12-08: `b77b2cbc1e1adaae0103a20dc5c97c08effe490da82f6af0044a25c1fd1fd256`
