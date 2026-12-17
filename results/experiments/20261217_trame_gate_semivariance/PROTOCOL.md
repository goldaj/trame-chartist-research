# Predeclared test: signed semivariance acceleration, BTC H+1

Measure whether realized squared returns move from negative to positive (or vice
versa) from the first to second half of a completed hour, independently of
whether that hour was large. The sign of late-minus-early normalized signed
semivariance is the candidate input. Fit a single penalized scalar logistic
coefficient as an offset to the frozen CUT decision margin, and test:
(1) use it everywhere, (2) fit and use it only in the independently trained
2017–2019 large-movement gate. Also run a shape control: signed semivariance
over the whole hour without half ordering, fit on exactly the same samples.
The first minute uses its own open-to-close move; later minutes use consecutive
closes. Drop incomplete hours. Causal alignment uses the previous completed
bar, identical target origins for every comparison, 2017–2019 training
and 2020–2021 monitor. Do not load 2022–2026. Aggregate date-preserving
weekly bootstrap intervals. No threshold, start date, half size, or sign
retuning on the monitor. Treat as exploratory, not a held-out claim; require
positive effects in both years and a positive pooled interval before advancing.
