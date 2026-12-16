# VALID — Quatre ans d’historique n’aident pas autant qu’une année mieux adaptée
Les deux décodeurs d’amplitude H+1 restent figés, mêmes entrées, mêmes seuils établis en 2017, et même support de **17 519 heures par lot**. On change seulement les observations qui alimentent le modèle. Plus bas est meilleur.

| Entraînement | N | Histogramme Brier 2018–19 / 2020–21 | Linéaire Brier 2018–19 / 2020–21 |
|---|---:|---:|---:|
| 2017 | 8 760 | 0,206381 / 0,204664 | 0,209013 / 0,204375 |
| Fin de fenêtre 2016, même N | 8 760 | **0,205815 / 0,204198** | **0,206614 / 0,203738** |
| 2014–17 | 34 934 | 0,205842 / 0,204218 | 0,207491 / 0,203878 |

Les deux alternatives réduisent la perte Brier par rapport à 2017, et les intervalles descriptifs appariés pour ces comparaisons excluent zéro sur les deux lots. Mais le lot court 2016 donne des scores légèrement meilleurs que le corpus long pour les deux modèles ; cet écart court-long n'a pas été testé pour significativité. L'exact ne confirme pas une préférence stable, surtout en 2020–21. Le protocole est strictement rétrospectif avec alphabet 2017 connu avant test ; ce n'est pas une simulation d'une prévision déployée en 2016.

Autrement dit, **le choix de la période d'entraînement compte autant que son volume** dans ce test. Ne pas adopter 2016 comme nouvelle règle sélectionnée rétrospectivement. À répliquer avec une succession de fenêtres d'origine prédéfinies et une durée appariée. Le premier calcul a révélé une journée supplémentaire dans la série brute 2020–21 ; l'intersection avec le support publié la retire pour cette comparaison. Aucun signal directionnel, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
