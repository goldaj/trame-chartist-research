# D1-927 · DUO DE MESURES

La prochaine lettre théorique est forcée malgré une lecture ambiguë sur 826 fenêtres. Les rythmes complémentaires, qui avaient montré un petit écart exploratoire H+1 avec TRAIN long, n'en montrent pas à J+1.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Duo de mesures | 826 | 53,749 % | 53,375 % |
| Rythmes complémentaires | 929 | 53,181 % | 52,646 % |
| Lecture unique | 857 | 53,741 % | 51,757 % |
| Échec de lecture | 647 | 54,224 % | 53,791 % |
| Durée sur la coupe | 826 | 53,579 % | 53,333 % |
| Marginales | 0 | 54,130 % | 53,553 % |

Écart du bras principal −0,772 point (IC95 % par mois [−1,775 ; +0,324]). Il ne suffit pas de forcer le symbole hypothétique : le score évalué est une direction à échéance fixe, sur toutes les dates. Le témoin échec classe un peu mieux les directions pour ce modèle mais reste sous TWIN. La comparaison H+1/J+1 explore deux cibles, sans servir de validation indépendante. Réserve fermée.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/1a2fb40c731313bfecfcdab2ebd55054e8ffd462), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/duomesures_d1_927.py /tmp/trame-d927`. Aucun prix ou cas publié, aucune réserve.
