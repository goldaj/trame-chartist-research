# D1-922 · RÉCURRENCES EN DÉSACCORD

Les deux familles de récurrences prédisent des lettres incompatibles sur 371 préfixes. Ce sont des continuations mathématiquement permises, pas des labels de marché observés à l'avance. Le désaccord ne bat ni la coexistence sur les mêmes fenêtres ni TWIN.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Désaccord | 371 | 53,868 % | 53,291 % |
| Coexistence libre | 1 641 | 54,037 % | 53,766 % |
| Coexistence, même masque | 371 | 54,182 % | 53,359 % |
| Extinction | 1 791 | 54,309 % | 53,342 % |
| Durée sur la coupe | 371 | 53,868 % | 53,512 % |
| Marginales | 0 | 54,021 % | 53,732 % |

Déficit principal de 0,653 point (IC95 % de l’écart [−1,446 ; +0,161]). Ni l'alphabet des continuations ni la séparation dynamique ne produisent un gain robuste dans cet essai. Aucun nouveau mécanisme canonique comptabilisé.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/4f01b90f419707051baf48c1c6d701c7e004e830), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/recurrence_d1_922.py /tmp/trame-d922`. Aucun prix ou cas publié, aucune réserve.
