# VALID — Les désaccords horaires ne sont pas placés au hasard, mais le vote n'en profite pas

| Même menu de trois formes + CUT | 2020 | 2021 |
|---|---:|---:|
| Plafond réel avec les réponses | 67,738 % | 70,749 % |
| Plafond attendu par permutation des mêmes profils | 66,975 % | 69,882 % |
| Réparations rétrospectives observées / attendues | 956 / 889,6 | 1 483 / 1 407,3 |
| Vote natif | 56,668 % | 53,812 % |
| Vote des témoins, médiane | 56,690 % | 53,583 % |
| CUT | 56,830 % | 53,807 % |

Même mois, même côté CUT, mêmes combinaisons de désaccords et même volume de possibilités. Le déplacement des motifs conserve les cases sans désaccord ainsi que le recouvrement entre branches ; à l'intérieur d'une strate, l'espérance des réparations s'obtient par produit du nombre de possibilités et du taux d'erreur de CUT, exactement. Sur 512 permutations, aucune n'atteint le plafond oracle natif ; mais 295/512 et 80/512 atteignent le vote réel. Les permutations ne préservent pas la dépendance temporelle fine : ces nombres **ne sont pas des p-valeurs de prévision**. Le [contrôle de phase et miroir plus proche du marché](../20261216_valid_h1_shape_menu_oracle/REPORT.md) garde d'ailleurs un plafond quasi équivalent au natif. Conclusion étroite : les candidats localisent un peu mieux les erreurs que ce témoin très simple, mais les bonnes bascules ne sont toujours pas identifiées assez sûrement pour battre CUT.

Deux lots de 8 760 heures, empilement figé, aucune nouvelle optimisation. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py entrelacs.py chiral.py phase.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Réserve fermée ; les témoins permutés ne sont pas des signaux utilisables.