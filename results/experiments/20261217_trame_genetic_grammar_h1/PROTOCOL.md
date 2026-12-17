# Matched-budget genetic search of token definitions, BTC H+1

This changes the grammar, not which existing forecaster gets selected.
A genome picks 1 to 3 distinct measurements of completed BTC bars; each
measurement uses 3 training-quantile bins at fixed symmetric cutpoints
(0.20/0.80, 0.30/0.70, or 0.40/0.60). The composite token is the tuple of
bins. Feature menu fixed before training: returns over 1/2/4/8/16 bars,
bar body, log high/low, candle close position, short-long momentum,
three-bar roughness, volume ratio, and volatility-normalized return.
Only the most recent complete hourly bar and earlier data are used.

For each genome, the token estimates a smoothed residual against the same
locked CUT log-odds through one shrinkage step; never fit a token from the
period where it is being evaluated. Train on 2017→validate 2018 and
train 2017–18→validate 2019. Optimize the worse of the two log-loss gains
over unchanged CUT. An unchanged CUT (empty genome) can win. Six fixed
seeds; each genetic and uniform-random search scores 48 distinct genomes
under the identical menu and budget. Genetic search uses a fixed initial
population, elite mutation/recombination, and no search on the monitor.
Tie-break deterministically by smaller grammar and lexical genome.

Choose each seed's winner on the training-only score, then select one
representative per route by best training-only score without inspecting
monitor. Refit tokens on 2017–19, assess those two representatives on
the 2020–21 common monitor; report all seed validation wins, gate count,
decision flips and paired block confidence interval. High support and
positive annual directions are required to advance. No 2022–26 reserve,
no predictive claim based on discovery scores, and compare equal actual
genome evaluation counts. This tests this search space, not every genetic
method.
