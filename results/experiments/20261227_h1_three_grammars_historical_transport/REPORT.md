# H+1 · Transport chronologique de trois grammaires

[Protocole avant calcul](PROTOCOL.md). 5 fenêtres 2018–19, TRAIN croissant antérieur à chacune, 20 ajustements. 16 fichiers natifs vérifiés. Les fenêtres 2018 étaient TRAIN des pilotes initiaux ; 2019 déjà DEV : rétrospectif, pas indépendant. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Fenêtre | TRAIN | Test | LAST BA | RANK BA (borne Δ) | DOM BA (borne Δ) | HIER BA (borne Δ) |
|---|---:|---:|---:|---:|---:|---:|
| 2018-04 | 2151 | 2184 | 57.205 % | 53.039 % (-6.034 pp) | 57.585 % (-0.877 pp) | 55.803 % (-2.968 pp) |
| 2018-07 | 4335 | 2208 | 55.786 % | 53.869 % (-3.280 pp) | 54.713 % (-2.247 pp) | 54.080 % (-3.197 pp) |
| 2018-10 | 6543 | 2208 | 56.794 % | 55.107 % (-2.767 pp) | 56.271 % (-1.946 pp) | 55.113 % (-3.286 pp) |
| 2019-08 | 8751 | 1455 | 54.903 % | 54.597 % (-1.494 pp) | 54.903 % (0.000 pp) | 53.598 % (-2.950 pp) |
| 2019-11 | 10206 | 1455 | 57.119 % | 57.042 % (-1.061 pp) | 57.119 % (0.000 pp) | 54.252 % (-4.512 pp) |

**Conclusion** : LAST reste à 54,903–57,205 % sur ces cinq fenêtres, plus stable que le témoin journalier dans le [transport D1](../20261227_d1_three_grammars_historical_transport/REPORT.md). RANK et HIER ne gagnent aucune fenêtre, DOM gagne descriptivement Q2 2018 (+0,380 pp, borne −0,877), égale LAST sur les deux fenêtres 2019 et perd Q3/Q4. Aucune borne positive. Le résultat invite à chercher une information réellement différente au lieu d'étoffer l'alphabet du signe sur ces mêmes dates. N'en déduire aucune conservation hors période étudiée, aucun CUT apparié, aucune promotion, aucun retune.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `a373f164051cffd901552827e39280436a11f11b3ccdaef9b15ef8fe148d4193`. Aucun prix brut, poids ou résultat individuel publié.
