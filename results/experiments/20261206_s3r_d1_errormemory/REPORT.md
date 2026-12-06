# D1-84 · ERRORMEMORY

**Les erreurs récentes du modèle ne l'aident pas à prévoir le jour suivant.** Corriger TWIN par la moyenne de ses derniers résidus et sa fréquence de décision erronée obtient **53,02 %** contre **54,52 %** sans correction sur 1 826 jours. Écart −1,50 point (IC apparié mensuel 95 % [−3,05 ; +0,02]), aucune des cinq années devant TWIN. Aucun candidat promu.

| Variante | Précision équilibrée | Brier directionnel |
|---|---:|---:|
| TWIN gelé | 54,52 % | 0,247736 |
| Mémoire récente des erreurs | 53,02 % | 0,248203 |
| Erreurs retardées de 20 j | 54,17 % | 0,247967 |
| Même résumé avec prévalence et hausses seules | 53,58 % | 0,247918 |

1 785 jours ont l'historique exigé, 1 675 sont ajustables après la période de chauffe. 177 décisions changent. La fenêtre exclut même la cible se terminant à l'origine; le modèle mensuel n'utilise que des résidus déjà résolus avec 20 jours d'écart. Fixtures de mutation des futurs résidus et de trou historique, reproduction bit à bit des agrégats et sorties privées. Ni cible redéfinie, ni données réservées ouvertes.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_84_ERRORMEMORY.md) · [Code](../../../research/s3r_d1/errormemory.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.errormemory --out daily84`. La reconstruction préalable du TWIN de D1-38 est nécessaire; aucun détail par jour publié.
