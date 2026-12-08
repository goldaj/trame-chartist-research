# D1-617 EXCURSIONCLAUSE — fermer seulement après retour dans la zone

**Pas de gain.** Attendre le premier retour dans l'intervalle de deux bougies au lieu de clore à la première sortie modifie 242 décisions. Sur 1 826 jours, les deux scores sont presque identiques. Aucun progrès sur TWIN.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Marges seules | 53,597 % | 0,247772 | 71 / 87 |
| Coupe fixe | 53,309 % | 0,247975 | 104 / 125 |
| Première sortie | 53,478 % | 0,247940 | 124 / 141 |
| Sortie puis retour | 53,495 % | 0,247968 | 121 / 138 |

1 706 jours ajustés, dont 1 084 avec au moins un retour observé. Écart vs témoin de sortie +0,017 point, IC mensuel 95 % [−1,539 ; +1,446] ; vs coupe fixe +0,187 [−1,177 ; +1,603] ; vs TWIN −1,025 [−2,798 ; +0,709]. Le modèle ne confond pas une clôture extérieure du côté opposé avec un retour. Permet de distinguer retour observé et non résolu sans reconstruire ce que fait le prix à l'intérieur d'une heure. Le témoin fixe ne ferme qu'après l'arrivée d'une 5e barre, en gardant les 4 précédentes distinctes. Pas de score de prochain symbole.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/excursionclause_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.excursionclause_d1 sortie`. Vérifié : seuil strict, retour inclusif, passage opposé sans retour, préfixes immuables et mutation future. Deux replays exacts (0,69 et 0,60 s), JSON et prédictions privées identiques. Réserve 2022–26 fermée, aucun ordre, pas de rentabilité déduite.