# J+1: how many correct flips were already available?

On the exact same 363 days in 2021, TWIN did **55.711%** balanced accuracy. The unchanged two-vote rule reached **56.098%**; the four-cell updating gate reached **55.408%**. The predeclared diagnostic reproduces those event counts and then asks a different question: what if a selector knew the answers and kept only already-available correct flips?

| Candidate mask | H1 down R/H | H1 up R/H | H2 down R/H | H2 up R/H | Ceiling with answers |
|---|---:|---:|---:|---:|---:|
| Fixed two votes | 13/6 | 5/11 | 10/6 | 7/11 | **65.415%** |
| Online four-cell gate | 4/6 | 4/4 | 5/6 | 7/5 | **61.212%** |

R/H are repairs and harms relative to TWIN; H1/H2 here mean calendar half-years, not forecast horizons. Target counts are 178 down and 185 up. **16 repairs without introducing an error** would clear 60% even in the less favorable class mix available on either mask; 15 would not. The 35 useful flips in the fixed mask were real opportunities in hindsight, but selecting all 69 admitted 34 harms. The updating gate discarded too many repairs: it retained only 20, and still introduced 21 harms.

The oracle values are **ceilings using known outcomes**, not predictions or evidence of independent validation. No threshold was tuned and the 2022–2026 reserve remained closed. Original fit and decisions are unchanged. Replay: `python replay.py <published-feedback-replay.py> <pinned-script-directory> <local-bitstamp-and-twin-corpus>`. The original replay is verified by its exact Git blob hash and the wrapper emits only the aggregate table.
