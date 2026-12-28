# Transfert H+1 : apprentissage après chaque réponse

Protocole gelé `0e4f963ec498f7fd89bc22f28de8d4a13b7c273e`. 16 évaluations sur 8726 origines TRAIN 2018 et deux fenêtres historiques de 1430 heures DEV 2019. 32 fixtures PA exactes, 16 SHA-256 vérifiés; aucun autre fichier ni réserve. Exécution Python un CPU, sous 60 secondes. Les réponses sont utilisées seulement après leur prédiction, les deux fenêtres repartent de l'état TRAIN. Les dates ne sont pas celles de CUT gelé, pas de comparaison appariée.

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST (2 fenêtres) | Borne delta BA pp (2 fenêtres) |
|---|---:|---:|---:|---:|
| LAST | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| PA-LAST-FROZEN | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| PA-LAST-ONLINE | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| PA-RICH-FROZEN | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| PA-RICH-ONLINE | 55.122 | 56.932 | 0 / 1 | 0.000 / 0.000 |
| AVG-RICH-FROZEN | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| AVG-RICH-ONLINE | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| PA-RICH-DELAY | 55.122 | 56.863 | 0 / 0 | 0.000 / -0.141 |

La première fenêtre : 1307 mises à jour riches, pourtant **aucune décision distincte de LAST** dans les huit bras. Seconde : 1268 mises à jour, riche ONLINE change une décision, réparant une hausse; borne descriptive 0. Le retard supplémentaire change deux décisions, répare une hausse mais détériore une baisse; zéro gain brut. La moyenne courante et les modèles gelés reproduisent LAST sur ces origines. Une mise à jour des poids fréquente n'implique pas que la décision change. Le résultat J+1 en faveur d'un PA faible n'est pas généralisé à H+1, où le prédicteur initial reproduit déjà le témoin. Aucune promotion ni retouche sur ces périodes réutilisées. Les métriques agrégées seules sont publiées; ni prix, poids, prévisions individuelles. Données Bitstamp préexistantes, usage de recherche historique non commercial, code original uniquement sous licence du dépôt.

Reproduction : `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR` sur archives nommées et qualifiées, voir SHA-256 dans code et agrégats.