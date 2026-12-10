# D1-928 · Trois leaders possibles sans consensus

Sur 1 826 dates, 1 026 ferment sans qu’une lettre soit potentiellement en tête dans les trois lectures. Comparaison au [protocole préenregistré avant calcul](https://github.com/goldaj/trame-chartist-research/commit/daf57fe03de521ebd8598068cd9899eb5625ca30).

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Trois leaders sans consensus | 1 026 | 54,147 % | 53,062 % |
| Consensus autorisé | 1 210 | 54,156 % | 53,367 % |
| Consensus autorisé, même masque | 1 026 | 54,241 % | 52,977 % |
| Leaders garantis distincts | 78 | 53,774 % | 53,147 % |
| Rangs sans aucun ex æquo | 23 | 53,664 % | 53,164 % |
| Durée sur la coupe | 1 026 | 54,029 % | 53,308 % |
| Marginales | 0 | 53,664 % | 53,214 % |

Écart principal −0,373 point (IC95 % par mois [−1,435 ; +0,703]). Cette grammaire change bien la coupe mais ne bat pas TWIN. La différence avec le témoin au même masque change de signe entre durées d'entraînement. Gardes UTC et deux rejeux réussis, aucun résultat par cas ni accès à la réserve. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/hallrank_d1_928.py /tmp/trame-d1-928`.
