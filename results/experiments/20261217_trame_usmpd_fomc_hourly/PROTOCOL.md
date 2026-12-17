# BTC H+1 event study: independent FOMC market response

Use Statements (regular only) and Minutes separately from the San Francisco
Fed USMPD. The workbook is a later LSEG-based reconstruction, not an archived
historical signal and not evidence a user could download it in 2017–2021.
Only parse rows dated 2017–2021. No published principal component or
orthogonalized series, no interpolation, no other event categories. The
publisher's raw window for these two sheets is release −10 to +20 minutes.
Use America/New_York with DST, then UTC. Allow a five-minute safety buffer
after window close, then the first UTC hourly forecast origin at or after
that time. Only use the bank's next realized direction, never the concurrent
hour's BTC return. Same-origin CUT is the baseline. Statements may be followed
by press conferences which overlap the BTC target; this is a confound, not
another input. Report coverage of UST2Y, SPFUT and TIPS10Y but use only the two
first, with zero and missing omitted from switching.

The only switch is positive when S&P E-mini futures rise and two-year yields
fall in the event window, negative on the opposite pair; leave CUT unchanged
if the inputs disagree. No fitting or threshold optimization. Compare the
ex-ante rule against CUT on the same event origins, separate 2017–2019 and
2020–2021. Record flips, errors repaired, harms, exact paired sign test, and
the hypothetical perfect aligned switch capacity on the entire monitor.
This is explicitly exploratory and not a market-wide score. Retain the
closed 2022–2026 BTC reserve and do not infer real-time availability without
reconstructing the input from an appropriately timestamped market feed.
