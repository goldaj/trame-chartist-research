# H+1 — Le natif et le synthétique ne se renforcent pas durablement

24 h de contexte Kraken, une heure de garde, et repli CUT pour les trous (8 734/8 760 puis 8 694/8 759 origines couvertes). Précision équilibrée :

| TRAIN → MONITOR | CUT | Natif | Synthétique | Natif retardé | Consensus |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 56,819 % | 56,944 % | 56,882 % | 56,853 % | 56,842 % |
| 2017–19 → 2021 | 53,813 % | 53,700 % | 53,563 % | 53,652 % | 53,837 % |
| 2020 → 2021 | 53,813 % | 53,738 % | 53,670 % | 53,555 % | 53,693 % |

Le natif train long en 2020 ne change que 69 décisions (40 réparations, 29 dégâts) ; sa borne appariée mensuelle basse du gain est **+0,012 point** sur cette année exploratoire, mais **−0,217 point** en 2021 (35 réparations, 45 dégâts). Le consensus 2021 train long change 32 décisions (17 réparations, 15 dégâts), avec une borne de **−0,066 point**. Il ne valide ni robustesse au changement d’année, ni gain confirmé. Brier et comptes détaillés dans [metrics.json](metrics.json), [rejeu](replay.py). La réserve est fermée.
