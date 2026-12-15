# VALID · Deux experts complémentaires relèvent le plafond rétrospectif J+1

Six sorties gelées : amplitude, ère, couloir, retour binaire, comptage des retours, occupation. Deux places en plus de TWIN. Comparer les deux meilleurs scores individuels sur le passé et le choix glouton qui maximise la masse d’erreurs TWIN couvertes sur ce même passé. Cette dernière règle choisit **retour binaire + amplitude** avant chaque année, sans consulter les labels de cette année. **L'arbitre qui utilise le menu pendant l'évaluation connaît chaque réponse** et peut changer à chaque origine : ce n'est pas le score d'un modèle de prévision.

| Lot | TWIN | Paire par score individuel, oracle | Paire par diversité des réparations, oracle | Six experts, oracle |
|---|---:|---:|---:|---:|
| 2019 (365 j) | 52,500 % | 57,403 % | 58,533 % | 59,647 % |
| 2020 (366 j) | 56,652 % | 60,075 % | 61,108 % | 61,431 % |
| 2021 (365 j) | 55,698 % | 59,255 % | 61,167 % | 61,448 % |

Sur 1 096 jours, la diversité relève l'oracle de **59,074 à 60,455 %** à deux places, soit **+1,382 point**, IC95 mensuel apparié [ +0,772 ; +2,002 ] points. 15 réparations supplémentaires possibles (4/4/7) sans perdre une réparation de la paire au score. Parmi 15 paires uniformes, 1/3/1 égalent ou dépassent selon l'année (la paire elle-même est incluse). Priorité : tester un routeur causal entre ces deux experts, à comparer à TWIN sans modifier leurs probabilités. **Aucun 60 % prévisionnel atteint ou confirmé**. Le menu est constitué d’expériences préexistantes, pas une famille découverte sur une réserve indépendante ; ne pas assimiler l’IC de différence à une borne confirmatoire de performance.

Rejouer depuis la racine du corpus : `PYTHONPATH=. python check.py chemin/menu_familles/check.py chemin/d1_rearmed_return_counts/check.py chemin/d1_signed_run_normal_form/check.py chemin/d1_extrema_timestamps/check.py`. Le premier répertoire doit contenir les trois modules `amp.py`, `era.py`, `lane.py` référencés par le menu. Exécuter avec un fil CPU, mêmes empreintes et données. Ni prix ni scores par jour ni données 2022–26 publiés.
