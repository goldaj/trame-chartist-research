# D1-923 · TRADUCTION À DEUX DIALECTES

La traduction locale cohérente en présence d'un échec global ferme 165 préfixes. Ce résultat porte sur la direction du BTC, pas la reconstruction du symbole volume.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Dialectes de mèches | 165 | 53,385 % | 52,918 % |
| Dialectes alternés | 364 | 53,640 % | 53,079 % |
| Conflit global | 1 759 | 53,708 % | 53,613 % |
| Conflit global, masque apparié | 165 | 53,385 % | 52,867 % |
| Durée sur la coupe | 165 | 53,606 % | 53,139 % |
| Marginales | 0 | 53,479 % | 52,961 % |

Entraînement long : −1,135 point contre TWIN (IC95 % par mois [−2,202 ; −0,056]), et même précision équilibrée que le témoin global à masque identique. Un appariement de score ne garantit pas des décisions identiques. Le contexte de mèche n’apporte pas de gain dans cette cohorte, y compris avec le TRAIN court. Port sans nouvelle grammaire canonique.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/79fac1d9f6ed042994e4fd7f0eeadd91f4251856), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/translate_d1_923.py /tmp/trame-d923`. Aucun prix ou cas publié, aucune réserve.
