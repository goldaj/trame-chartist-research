# Where the BTC baselines fail by move size

The [frozen diagnostic](PROTOCOL.md) rebuilt both horizon returns strictly from UTC minute candles through 2021. The reconstructed close-to-close signs matched **every** label in both forecast banks: 43,800 hourly and 1,826 daily observations including TRAIN. Bins were fixed from 2017–2019 and measured on 2020–2021 only. No predictor was retrained.

| 2020–2021 balanced accuracy, bands from smallest to largest | Baseline overall | Five bins |
|---|---:|---|
| H+1 by next move size (hindsight) | 55.31% | 53.05%, 57.56%, 58.12%, 57.13%, **49.45%** |
| H+1 by latest known move size | 55.31% | 54.73%, 54.96%, 55.63%, 56.15%, **54.83%** |
| J+1 by next move size (hindsight) | 56.32% | 58.12%, 53.38%, 62.05%, **47.53%**, 61.19% |
| J+1 by latest known move size | 56.32% | 55.83%, 59.29%, 55.99%, 55.95%, 55.40% |

At H+1 the future largest band is above about **0.83%** absolute close-to-close return. It contains 3,227 hours and 20.79% of all hourly misses. Accuracy in this band is 48.27% in 2020 and 50.15% in 2021. Knowing that the **previous** hour was in the largest band does not identify this failure: the resulting scores are 58.22% and 52.91%, respectively. Smallest future moves contain only 18.77% of hourly errors, so the plateau is not simply near-zero labels.

At J+1 the next-move band from roughly **2.64% to 4.87%** contains 155 days and 25.62% of daily errors. Its weak scores repeat by year (48.58%, 46.90%), unlike a similarly sized **previous** move band (61.13%, 51.84%). The larger future daily band actually scores 61.19%, on 127 days; it is not an achievable 60% forecast because the size of the next move is unknown before prediction. With only 731 monitor days, all subgroup results remain descriptive.

**Implication:** test an independent, observable precondition for unusually large upcoming hourly moves, rather than redefining direction or blindly switching on the last large movement. No selective model or higher global score is claimed. [Runner](run.py) pins both forecast banks; [metrics](metrics.json) include sizes, class counts, annual diagnostics, exact TRAIN cutpoints. No reserve or trading outputs.
