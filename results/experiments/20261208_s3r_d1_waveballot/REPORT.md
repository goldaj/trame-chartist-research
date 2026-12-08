# D1-405 WAVEBALLOT — un décodeur non linéaire sur la même grammaire
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/waveballot_d1.py) · [Agrégats](metrics.json)

Les votes de [D1-393](../20261208_s3r_d1_rangeballot/REPORT.md) sont inchangés. Les 24 projections périodiques fixes testent si un décodeur non linéaire exploite mieux les mêmes champs, sur 1 826 jours dont 1 706 ajustables.

| Information | Décodeur | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---|---:|---:|---:|
| Votes des bornes + marges | Projections | 53,334 % | 0,247860 | 99 |
| Votes des bornes + marges | Linéaire | 52,377 % | 0,247770 | 212 |
| Marges seules | Projections | 53,419 % | 0,247816 | 147 |
| Marges seules | Linéaire | 53,148 % | 0,247696 | 191 |
| TWIN | Inchangé | 54,521 % | 0,247736 | 0 |

Les projections font nominalement +0,958 point vs le linéaire sur les mêmes votes, mais l'IC 95 % par mois traverse zéro [−0,392 ; +2,298]. Elles réduisent aussi les décisions changées, donc ce résultat ne démontre pas une meilleure extraction des interactions. Sur les projections, enlever les votes ne dégrade pas le score brut. Pas de nouveau repère, réserve fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/waveballot_d1.py daily405/a`. Fixtures et hachages vérifiés. Deux répétitions exactes ; SHA-256 agrégat `d6790d9811345c14e327012c428a6189dc9fed00a8700233d8cf62035da6e4d1`, archive privée `8972022d14a415c824af6c77431ce7df9c1e4faadcd5d923a2c5e459554cfd07`.
