# A high oracle ceiling can be mostly a threshold artifact

This [predeclared coverage audit](PROTOCOL.md) asks which frozen experts could correct errors, not how to choose those experts without the answers. The chosen rosters of size one, two or three were selected using only 2017–19 labels. Monitoring is 2020–21. The reserve was not used.

| Oracle capacity (balanced accuracy) | H+1, 17,520 hours | J+1, 731 days |
|---|---:|---:|
| Frozen reference, no oracle | 55.308% | 56.317% |
| Train-selected one candidate | 77.660% | 77.638% |
| Train-selected two | 84.548% | 86.432% |
| Train-selected three | 86.307% | 87.563% |
| All candidates | 87.619% | 88.819% |
| All except the prior-only control (diagnostic) | 75.211% | 75.005% |

The single candidate selected for both horizons is the archive's `constant` control. Its probability is exactly equal to the prior on every row; the strict above-prior rule consequently votes down every time. It contributes 2,125 of the exclusive hourly repairs and 92 of the exclusive daily repairs, and about half the full balanced-accuracy lift under exact Shapley allocation. A pair of constant up/down votes would give a trivial 100% label-aware ceiling on any dataset. That is not evidence that the switches are detectable.

Even with all candidates, 2,218 of 7,830 hourly baseline errors and 89 of 320 daily errors cannot be corrected by choosing among the recorded votes. Among nonconstant votes, min15 at H+1 and Daily at J+1 contributed the most Shapley lift on these panels. The practical experiment should test **whether a genuinely new forecast supplies correct directions at reproducible times**, not add a dummy expert just to inflate the oracle. The oracle figures do not represent returns or forecasts, and do not advance the 60% deployable objective.

[Reproduction code](pilot.py) and [full metrics](metrics.json).
