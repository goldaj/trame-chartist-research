# Genetic evolution of the token did not improve CUT
The equal-budget protocol was registered before scoring. Each method evaluated
48 distinct nonempty genomes per seed under the same menu, six seeds each.
Unlike the earlier genetic router, this trial evolves the actual feature
tuple and quantile cuts constituting one token.

**All 12 training-only winners were the unchanged CUT, with no active
grammar.** The best nonempty worst-fold log-loss improvement was −0.003965
for evolution and −0.004231 for uniform random. Evolution located a slightly
less harmful active grammar under some seeds, but none improved on the
reference in the training-only selection. Both methods therefore made zero
direction changes in the 17,520-hour monitor and retained **55.308%** balanced
accuracy. The annual 56.830% and 53.807% are the same unchanged reference,
not new outputs. Token input positions were constructible on 17,520
monitor hours, but no nonempty grammar was activated.

This is evidence against spending a larger budget on this particular
bar-derived menu and residual decoder. It does not show that genetic
algorithms are universally ineffective; giving the grammar genuinely
independent measurements or a different objective remains open. No
2022–2026 data were loaded. No monitor result was used to choose a rule.

Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py PATH_TO_FORECAST_RECOVERY`.
Metrics retain every seed's actual evaluation budget, its best nonempty
candidate and the two training validation gains.
