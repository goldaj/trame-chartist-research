# D1-603 TICOFFSETS — rétablir les achats officiels, puis agréger

[Protocole](PROTOCOL.md) gelé avant l’audit (b2367450e80d73d290b6cb496436cde35b659828). Corrections de [D1-599](../20261208_s3r_d1_ticcomposition/REPORT.md) et [D1-601](../20261208_s3r_d1_ticregime/REPORT.md). Sur quatre premières éditions, lignes 5/8 privées, 10/13 officielles, 30 totale ; dernières colonnes observées uniquement. Somme exacte au dixième de milliard pour éliminer les effets d’arrondi en virgule flottante. On ne somme pas les classes d’actifs pour décider du signe de chacune.

| Mois observé et édition | Treasuries privés / officiels / somme | Actions US privées / officielles / somme | TIC total |
|---|---:|---:|---:|
| 2021-07 [2021-09-16](https://home.treasury.gov/news/press-releases/jy0360) | 10.4 / -0.2 / 10.2 | -28.9 / -5.4 / -34.3 | 126 |
| 2021-08 [2021-10-18](https://home.treasury.gov/news/press-releases/jy0414) | 51.6 / -20.9 / 30.7 | 8 / 0.6 / 8.6 | 91 |
| 2021-09 [2021-11-16](https://home.treasury.gov/news/press-releases/jy0489) | 8.9 / -7.6 / 1.3 | -12.7 / 1.8 / -10.9 | -26.8 |
| 2021-10 [2021-12-15](https://home.treasury.gov/news/press-releases/jy0537) | -50.9 / 7.3 / -43.6 | -22.4 / 0.6 / -21.8 | 143 |

**Trois sur quatre** comportent une opposition au total après agrégation, comme avec le secteur privé seul : aucune inversion de signe parmi les huit cellules comparées. Le secteur officiel seul donne aussi trois sur quatre mais sur **d’autres mois** : en août il présente une opposition absente du privé, en octobre l’inverse. L’agrégation change les amplitudes : septembre Treasuries +8,9 Md$ privés se réduit à +1,3 Md$ avec le secteur officiel ; octobre, la part du résiduel après retrait des deux classes passe de 151,3 % du total à **145,7 %** (208,4 Md$). Le résiduel mélange d’autres flux et n’est pas assimilable aux banques. Le début exact de disponibilité demeure inconnu.

[Métriques](metrics.json), deux calculs identiques : `node research/token_grammar/ticoffsets_d1.mjs`. Aucun essai prédictif, aucun signal BTC revendiqué. La qualification de couverture reste traitée séparément.
