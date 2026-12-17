# A fixed three-bar token: BTC versus USD/JPY as targets
Both targets use the same hourly origin dates and require a nonzero quantized
next-bar open-to-close return and three available older bars in each market.
The most recent input bar closed one hour before target open; no missing FX
observations are carried forward. Use the same whole-bp clipping in both
markets. Train 2017–2019; test 2020–2021 only. The token is the ordered sign
of the three older bars plus a high/low absolute return in the last input
(training 75th-percentile cutoff). Estimate token-conditioned probability
with 12 pseudo-observations at the training prior, and classify against that
prior. Compare the same estimator using only last sign or UTC hour of week;
quantify paired weekly-bootstrap intervals. This is a fixed, distinct
test, not the previously published CUT/TWIN models. Evaluation is conditional
on both markets being observed and target moves being nonzero; not
an all-origin operational forecast. Do not select or refit on the monitor.
