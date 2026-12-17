# J+1: the 60% result did not replicate on 2021

The unchanged two-opposing-vote rule reached **56.098%** balanced accuracy on 363 matched 2021 days, versus **55.711%** for TWIN (+0.387 percentage point). It corrected 35 calls and harmed 34. Both halves were slightly positive (+0.556 and +0.167 points), but the paired UTC-week interval was **[−3.460,+4.096] points**. The rule did not reproduce its exploratory **60.667%** result on 2020 and is not promoted.

The expert tables used 1,093 matched pre-2021 fit origins. There were 172 eligible days on which at least one expert opposed TWIN and 69 actual flips. Five hundred blind allocations matching those 69 flips in each half-year and TWIN vote averaged 53.630%; 9.4% scored at least as well as the real rule. That comparison supports continuing to study selectivity, not a directional accuracy gain relative to unmodified TWIN.

The 2021 year is a chronological historical replication but not an untouched confirmatory set. No tuning after the replay; the post-2021 reserve remained closed. Reproduce with `python replay.py <pinned-script-directory> <local-bitstamp-and-twin-corpus>`. It uses the same four source pins as the earlier audit and emits only aggregates.
