# D1-382 · VOLUMEVOUCHER : le délai aide face à l’instantané, pas face au témoin permuté

Donner deux heures de validité aux jetons de volume apparie 7 250 des 9 769 chocs horaires (74,2 %), contre 6 484 (66,4 %) à la même heure. Le délai moyen est d’environ une heure et 820 fenêtres sur 1 706 gardent un crédit ouvert. Avec le volume permuté, la règle apparie encore 7 072 chocs (72,4 %).

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Crédits à deux heures | 53,894 % | 0,247681 |
| Crédits valides à la même heure | 52,809 % | 0,247674 |
| Crédits avec volume permuté | 53,707 % | 0,247565 |
| Marges simples | 52,681 % | 0,247755 |

L’écart brut face à l’instantané est de +1,085 point (IC apparié mensuel [+0,161 ; +2,067]), mais sa borne corrigée atteint juste zéro. Face au volume permuté, l’écart est +0,186 point (IC [−0,613 ; +0,987]) ; face à TWIN, −0,627 point (IC [−2,078 ; +0,807]). Prolonger la durée augmente l’appariement, sans isoler de bénéfice de l’ordre réel ni de gain contre le repère.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/volumevoucher_d1.py), [agrégats](metrics.json). Deux répliques identiques ; consommation unique, ordre, expiration, état ouvert et garde vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/volumevoucher_d1.py daily382/a`. Réserve fermée ; pas de sortie par origine.
