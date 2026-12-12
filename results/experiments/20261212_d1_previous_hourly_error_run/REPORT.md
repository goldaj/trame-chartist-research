# D1 — La mémoire des erreurs horaires ne répare pas les accords quotidiens

731 jours MONITOR 2020–21, dont 728 avec fenêtres communes ; **516 jours** où TWIN et le censuré sont d’accord avec fenêtre complète. Les mots d’erreur H1 utilisent uniquement des résultats horaires déjà clos strictement avant l’origine J+1. Précontrôle UTC local passé.

| Bras | BA | Réparées / dégradées | Gain vs TWIN, IC 95 % mensuel |
|---|---:|---:|---:|
| TWIN | 56,317 % | 0 / 0 | référence |
| Erreurs H1 fraîches, accords seuls | **53,332 %** | 35 / 57 | [−5,111 ; −0,816] pp |
| Rotation de six heures | 54,607 % | 29 / 43 | [−3,962 ; +0,418] pp |
| Erreurs H1 retardées d’un jour | 55,413 % | 25 / 32 | [−2,670 ; +0,984] pp |
| Signe H1 observé sans erreurs modèle | 54,763 % | 21 / 32 | [−3,150 ; +0,015] pp |
| Correction hors restriction d’accord | 51,601 % | 23 / 58 | [−7,183 ; −2,244] pp |

Le primaire ouvre un espace de correction que le routeur entre sorties n’a pas, mais fait **−2,985 points** et moins bien que le retard. Conserver la leçon (il faut une source qui répare de nouveaux cas), rejeter ce mécanisme et ne pas améliorer son seuil sur MONITOR. Aucune cotation de carnet utilisée.

Rejouer les tests UTC puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté. [Protocole](PROTOCOL.md), réserve fermée.
