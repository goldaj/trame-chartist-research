# VALID — Même un routeur parfait entre miroir et retour simple plafonnerait à 56,49 %

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu des cinq BA du [pilote](../20261212_d1_signed_mirror_pilot/REPORT.md), sans nouveau choix d'apprentissage ni de seuil : **1 826 jours**, 843 non-hausses et 983 hausses, TWIN **54,521 %**.

| Ensemble de corrections d'erreurs TWIN | Non-hausses | Hausses | BA si seules ces corrections sont appliquées avec accès aux labels |
|---|---:|---:|---:|
| Miroir | 12 | 15 | 55,995 % |
| Retour simple | 8 | 7 | 55,351 % |
| Intersection | 4 | 2 | 54,860 % |
| Union miroir + retour simple | **16** | **20** | **56,487 %** |
| Union avec témoins fixe et tourné | 51 | 69 | 61,055 % |

Même en supposant les **42** réparations des deux parseurs disjointes et toutes de la classe la plus rare, le plafond relâché ne dépasse pas **57,012 %**. Il faudrait au moins **93** corrections uniques parfaites, et davantage si la classe majoritaire contribue ; les 36 corrections réelles du couple sont loin du budget. **Ne pas entraîner de routeur entre ces deux sorties sur ce lot.** Les témoins ajoutent 84 corrections uniques à cette union ; ce sont deux modèles plus faibles en score observé et non des règles qui sauraient reconnaître les bons jours. Le 61,055 % est un oracle, pas un candidat ni une raison de retenir un témoin. Un nouvel ajustement ou une autre source créera potentiellement des décisions différentes : ce calcul ne les borne pas.

Rejeu avec `twin_input.py` de la [reconstruction TWIN](../20261212_valid_twin_reference_replay/REPORT.md) et `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` depuis racine des entrées gelées. Parité arrondie contrôlée ; aucun résultat individuel ni accès à la réserve.