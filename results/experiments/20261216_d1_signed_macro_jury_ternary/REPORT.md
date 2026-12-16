# D1 — Un vote neutre ne suffit pas à sauver le jury macro

| Route J+1 | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Vote de trois experts | **62,675 %** | 52,073 % |
| Jury binaire rejoué, tel que codé lors du pilote | 58,785 % | 52,513 % |
| Jury binaire, signe du taux corrigé | 59,213 % | 51,684 % |
| Jury ternaire, sans forcer une opinion neutre | 58,633 % | 51,376 % |
| Jury ternaire sur éditions retardées | 58,271 % | 53,877 % |

La neutralité s’applique à au moins un signal sur 38 des 95 désaccords en 2020, et 21 des 82 en 2021. Le jury ternaire fait 12 / 16 corrections et 24 / 18 nouvelles erreurs, comparé au vote majoritaire. Il ne fait pas mieux que les éditions retardées en 2021 ni que la référence TWIN sur les deux lots. La correction de signe ne valide pas non plus un gain : le bras corrigé passe de +2,56 points vs TWIN en 2020 à −4,01 en 2021.

**Rectification du pilote :** la condition haussière recodée utilise maintenant la baisse conjointe du taux réel et de sa pente. Le bras original utilisait leur hausse, et ses anciens résultats sont reproduits bit pour bit. Voir [erratum](../20261216_d1_signed_macro_jury/ERRATUM.md). Les mesures ne doivent pas être considérées comme un nouveau signal exploitable. Précontrôle UTC, même masque et mêmes heures de disponibilité; réserve 2022–26 fermée. `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
