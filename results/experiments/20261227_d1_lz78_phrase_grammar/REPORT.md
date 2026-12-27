# J+1 · Découpage LZ78 causal

[Protocole avant calcul](PROTOCOL.md). 2891 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. 3652 bits de signes : FIX4 913 tokens terminés, aucun suffixe ; ALT 913 et 1 bit ouvert ; LZ78 498 tokens terminés, 3 bits ouverts, dictionnaire 498 entrées. Ce n'est pas le ratio de compression en bits encodés (coût du dictionnaire non compté). Fixtures de reconstruction intégrale, invariance du passé et update après score PASS ; deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Replis LAST | Δ LAST pp | Borne 5% pp | Δ FIX4 pp | Borne 5% pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 0 | 0.000 | 0.000 | 6.040 | 3.055 |
| FIX4 | 51.322 % | 51.026 % | 0 | -6.040 | -9.277 | 0.000 | 0.000 |
| ALT | 49.995 % | 50.889 % | 0 | -7.367 | -10.794 | -1.327 | -5.026 |
| LZ | 52.158 % | 53.352 % | 0 | -5.204 | -9.835 | 0.836 | -3.463 |
| LZ-AGE | 53.295 % | 53.762 % | 0 | -4.067 | -8.161 | 1.973 | -1.697 |
| ONLINE-LZ | 51.987 % | 53.352 % | 0 | -5.375 | -10.119 | 0.664 | -3.599 |

**Conclusion** : découpage inventoriant causalement les mots inconnus réduit le nombre de tokens mais ne prédit pas mieux. LZ 52,158 %, LZ-AGE 53,295 %, ONLINE-LZ 51,987 %, FIX4 51,322 %, ALT 49,995 %, LAST 57,362 %. Aucune borne positive face au découpage fixe ni à LAST. Absence de nouveaux replis, donc le résultat ne s'explique pas ici exclusivement par rareté des cellules. La compression symbolique ne prédit pas mécaniquement la direction. Ne pas retuner les classes sur MONITOR, aucune promotion ni TWIN apparié.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont scores par année. Aucun prix brut, dictionnaire ajusté, poids ou résultat individuel publié.
