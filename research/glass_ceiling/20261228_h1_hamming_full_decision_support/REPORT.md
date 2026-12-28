# Certificat exhaustif des décisions de diffusion H1

Préenregistrement `c8f441860e911669c3cb819602e65145cf4b3eb5`, exclusivement TRAIN 2018 8726 origines, 12 SHA natifs, 504 fixtures kernel. Aucun fichier DEV lu. Les 4096 mots nominaux sont évalués, 2584 observés TRAIN et 1512 absents. Poids du noyau rationnels exacts : comptes lissés en entiers ×1024, puis multiplication par matrices q/p et signes de produits croisés exacts en Python. Comparaison numérique flottante vérifiée. Le signe LAST est celui de la table des deux classes à masse4 totale.

| Bras | Décisions différentes de LAST (4096) | Vues TRAIN | Non vues | Cas TRAIN concernés | Marge minimale alignée 2p−1 |
|---|---:|---:|---:|---:|---:|
| LOOKUP | 1860 | 1095 | 765 | 3343 | -99.967114 % |
| DIFF25 | 1036 | 497 | 539 | 1110 | -20.870851 % |
| DIFF50 | 863 | 373 | 490 | 766 | -5.060160 % |
| LOCK25 | 406 | 273 | 133 | 688 | -22.372050 % |
| LOCK50 | 0 | 0 | 0 | 0 | 1.334569 % |

**LOCK50 reproduit LAST sur 4096/4096 mots nominaux**, incluant tous les mots non vus et tous les mots éventuellement réalisables. Sa marge alignée minimale est 1,334569 % sur 2p−1, soit environ 0,667285 point de probabilité de distance au seuil .5. Aucun mot à égalité. Par conséquent REV-LOCK50, qui ne modifie pas le dernier signe, prédit nécessairement la même direction que LAST aussi sur tout cube. De nouvelles observations avec ces mêmes paramètres gelés ne changeront pas cette égalité de décision. En revanche DIFF50 diffère sur 863 mots, dont 490 non vus TRAIN, 766 cas TRAIN concernés ; c'est un vrai changement de règle, sans validation indépendante. Cette preuve ne s'applique pas à un réentraînement, un seuil différent ou un autre encodage, et ne démontre ni stabilité temporelle ni impossibilité de prédire. Pas de nouveau backtest ; seuls agrégats, pas de clés, poids ni décisions individuelles. Reproduction `python run.py Q1Q2_DIR Q3_DIR Q4_DIR` sur archives natives.