# J+1 · Induction d'alphabet par fusion : résultats

[Protocole avant calcul](PROTOCOL.md). 2890 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. 56 fusions par méthode (64→8), partitions contrôlées exhaustives, disjointes et connectées. Fixture de permutation des labels MONITOR explicitée après premier calcul sans modifier l'ajustement ; deux exécutions finales identiques au premier résultat. Aucun accès réserve 2022–26.

| Bras | BA | Accuracy | Cellules ≥20 | Replis | Δ LAST pp | Borne 5% | Δ FIXED8 pp | Borne 5% | Réparations / dégradations vs FIXED8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 2 | 0 | 0.000 | 0.000 | 3.693 | -0.199 | 163 / 142 |
| FULL | 54.702 % | 54.172 % | 36 | 50 | -2.660 | -6.425 | 1.033 | -1.869 | 132 / 131 |
| FIXED8 | 53.669 % | 54.036 % | 8 | 0 | -3.693 | -7.598 | 0.000 | 0.000 | 0 / 0 |
| SUP8 | 51.652 % | 53.762 % | 7 | 0 | -5.709 | -11.150 | -2.017 | -5.663 | 132 / 134 |
| UNSUP8 | 54.451 % | 54.993 % | 8 | 0 | -2.911 | -7.813 | 0.781 | -2.468 | 106 / 99 |
| RANDOM8 | 48.729 % | 50.205 % | 7 | 3 | -8.633 | -13.547 | -4.940 | -7.851 | 132 / 160 |

**Conclusion** : SUP8 51,652 % contre UNSUP8 54,451 %, FIXED8 53,669 %, FULL 54,702 %, RANDOM8 48,729 % (une seule réalisation, ne pas généraliser). La fusion supervisée entraîne une perte, le groupe non supervisé ne bat pas significativement la partition fixe et aucun ne dépasse LAST 57,362 %. Les régularités TRAIN ne se conservent pas nécessairement hors période. Ce score LAST déjà observé [ne se transporte pas](../20261227_meta_d1_two_sign_transport/REPORT.md). Ne pas retuner les fusions sur ces dates. Aucune promotion ni TWIN apparié.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont résultats par année. Aucun prix brut, poids, partitions ajustées ou résultat individuel publié.
