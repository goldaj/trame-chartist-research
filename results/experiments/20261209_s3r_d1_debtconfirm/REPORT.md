# D1-775 · DEBTCONFIRM

En attendant **deux votes d’écart** pour confirmer l’ouverture de chacune des voix, les intervalles cumulés deviennent emboîtables à la minute : **1 270 jours sur 1 826 (69,6 %)** contre aucun pour [NESTEDDEBT](../20261209_s3r_d1_nesteddebt/REPORT.md). Parmi les demi-heures où les deux voix terminent, elles démarrent simultanément dans **90,3 %** des cas au seuil initial (46 234/51 213) et **33,8 %** au seuil deux (9 913/29 313). Permettre l’ouverture simultanée sans changer le seuil initial fait émettre sur 1 825 jours ; cela distingue l’effet de l'égalité de celui d'une ouverture confirmée.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Seuil 2, strict M1 | 1 270 | **54,521 %** |
| Seuil 2, simultanéité permise M1 | 1 765 | 52,539 % |
| Seuil 1, simultanéité permise M1 | 1 825 | 53,019 % |
| Seuil 2, strict M5 | 0 | 54,521 % (TWIN intact) |
| TWIN | — | 54,521 % |

Sous la règle candidate, le score est identique à TWIN à trois décimales, mais 104 décisions changent et l’IC 95 % par blocs mois couvre **[−0,987 ; +1,024] point**. Le modèle court monte à **54,944 % nominal**, non confirmé, et 325 choix diffèrent de TWIN. La famille est désormais testée avec des tokens réels ; les seuils et variantes restent un seul mécanisme. Aucun gain établi.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/debtconfirm_d1_775.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/debtconfirm_d1_775.py local_debtconfirm
```
