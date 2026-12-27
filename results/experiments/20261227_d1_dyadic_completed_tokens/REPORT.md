# J+1 · Blocs dyadiques clôturés : résultats

[Protocole avant calcul](PROTOCOL.md). 2906 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. Fixtures PASS, deux exécutions identiques, aucune réserve 2022–26.

| Bras | BA | Accuracy | Cellules ≥20 | Replis | Δ LAST pp | Borne 5% | Δ ROLL pp | Borne 5% | Réparations / dégradations vs ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 2 | 0 | 0.000 | 0.000 | 6.074 | 1.662 | 220 / 182 |
| ROLL | 51.288 % | 51.710 % | 16 | 0 | -6.074 | -10.739 | 0.000 | 0.000 | 0 / 0 |
| CLOSED | 50.121 % | 51.026 % | 16 | 0 | -7.241 | -12.095 | -1.168 | -4.227 | 122 / 127 |
| SHIFT | 53.081 % | 54.036 % | 16 | 0 | -4.281 | -8.470 | 1.792 | -1.575 | 140 / 123 |
| AGE | 51.708 % | 51.847 % | 41 | 32 | -5.654 | -9.431 | 0.420 | -3.593 | 146 / 145 |
| PART | 50.660 % | 51.026 % | 29 | 3 | -6.702 | -10.516 | -0.628 | -4.175 | 142 / 147 |

**Conclusion** : CLOSED 50,121 %, SHIFT 53,081 %, ROLL 51,288 %, AGE 51,708 %, PART 50,660 %. Aucun gain face à LAST 57,362 %, ni avantage confirmé d'une phase sur le glissant. L'emboîtement de blocs non chevauchants réduit les duplications au sein d'une échelle, mais les états horaires/quotidiens successifs peuvent rester redondants et les différentes échelles partagent des observations. Ce n'est pas une preuve d'indépendance des tokens. Ne pas retuner la phase ou la durée à partir du MONITOR. Aucune promotion ni TWIN apparié. Le score LAST déjà observé [ne se transporte pas](../20261227_meta_d1_two_sign_transport/REPORT.md).

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont résultats par année. Aucun prix brut, poids ou résultat individuel publié.
