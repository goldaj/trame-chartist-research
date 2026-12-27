# H+1 · Transfert verrouillé du découpage LZ78

[Protocole avant calcul](PROTOCOL.md), résultat quotidien connu. 8729 TRAIN 2018, 2866 DEV 2019, six bras. 16 fichiers natifs vérifiés ; trois segments sans bit entre eux ; fenêtre warmup commune. 11 685 bits au total, 2919 tokens FIX4 contre 1329 LZ, suffixes ouverts LZ 4/8/8 bits ; dictionnaire causal conservé mais préfixes reset sur trous. Reconstruction exacte de chaque segment, pas de ratio de compression en bits annoncé. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Δ FIX4 pp | Borne 5% pp | Changements vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55.970 % | 55.932 % | 0.000 | 0.000 | 0.179 | -0.163 | 0 |
| FIX4 | 55.791 % | 55.792 % | -0.179 | -0.512 | 0.000 | 0.000 | 42 |
| ALT | 55.779 % | 55.827 % | -0.191 | -0.753 | -0.012 | -0.682 | 93 |
| LZ | 55.970 % | 55.932 % | 0.000 | 0.000 | 0.179 | -0.163 | 0 |
| LZ-AGE | 55.970 % | 55.932 % | 0.000 | 0.000 | 0.179 | -0.163 | 0 |
| ONLINE-LZ | 55.787 % | 55.757 % | -0.183 | -0.394 | -0.004 | -0.433 | 13 |

**Conclusion** : LZ et LZ-AGE 55,970 % comme LAST, FIX4 55,791 %, ALT 55,779 %, ONLINE-LZ 55,787 %. La frontière apprise ne fournit aucun gain, même si elle réduit fortement le nombre de tokens. Le résultat quotidien négatif ne se transforme pas en amélioration horaire. Ne pas retuner les catégories sur DEV. Aucun CUT apparié, aucune promotion.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont comptes par segment, SHA256 `8aaa33c7e627474a3d5780a40be2fbd8b33adfbef9fd2cfd241a458f18c96eaf`. Aucun prix brut, dictionnaire ajusté, poids ou résultat individuel publié.
