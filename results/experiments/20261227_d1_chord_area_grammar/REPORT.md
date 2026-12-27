# J+1 · Aire orientée de trajectoire : résultats

[Protocole avant calcul](PROTOCOL.md). 2913 TRAIN 2012–19, 731 MONITOR 2020/21, 6 bras. Fixtures PASS, deux exécutions identiques après correction d'un nom de variable dupliqué (erreur de syntaxe avant calcul, aucune règle modifiée). Aucune réserve 2022–26.

| Bras | BA | Accuracy | Cellules ≥20 | Replis | Δ LAST pp | Borne 5% | Δ END pp | Borne 5% | Réparations / dégradations vs END |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 2 | 0 | 0.000 | 0.000 | 4.162 | 1.416 | 139 / 133 |
| END | 53.200 % | 56.088 % | 4 | 0 | -4.162 | -7.141 | 0.000 | 0.000 | 0 / 0 |
| AREA | 52.391 % | 53.899 % | 8 | 0 | -4.971 | -9.469 | -0.808 | -3.107 | 49 / 65 |
| CROSS | 49.879 % | 50.068 % | 12 | 0 | -7.483 | -12.042 | -3.321 | -6.121 | 90 / 134 |
| BAG | 49.912 % | 51.573 % | 8 | 0 | -7.450 | -11.338 | -3.287 | -5.383 | 35 / 68 |
| REVERSE | 46.646 % | 46.922 % | 8 | 0 | -10.716 | -15.740 | -6.553 | -9.347 | 76 / 143 |

**Conclusion** : AREA 52,391 % dépasse REVERSE 46,646 % en valeur brute, mais reste en dessous de END 53,200 %, et de LAST 57,362 %. CROSS et BAG proches de 50 %. L'ordre de trajectoire semble échapper au témoin désaligné, sans gain prédictif additionnel établi. Il s'agit du même score simple non transporté dans le [diagnostic des deux signes](../20261227_meta_d1_two_sign_transport/REPORT.md). Ne pas retuner la fenêtre/aire sur MONITOR. Aucune promotion, TWIN non apparié.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json) incluant les scores annuels. Aucun prix brut, poids ou résultat individuel publié.
