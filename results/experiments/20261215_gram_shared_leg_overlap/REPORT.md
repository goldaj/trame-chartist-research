# GRAM — Un morceau partagé crée de l’accord, pas une prévision

Sur 512 chemins synthétiques exhaustifs, le dernier mouvement est comparé au mouvement sur sept pas. Dans le premier bras, il est inclus dans ces sept pas. Dans le second, on décale la fenêtre longue d’un pas sans modifier sa durée ni l’alphabet. Le futur est indépendant et n’est dans aucune fenêtre.

| Relation | Accord des signes rapide/lent | Corrélation des signes | Plafond sur le signe futur |
|---|---:|---:|---:|
| Même dernier pas inclus dans le bloc lent | 336/512 (65,63 %) | 0,313 | 256/512 |
| Fenêtres disjointes | 256/512 (50 %) | 0 | 256/512 |

Les deux signes ont des marges équilibrées. Dans chaque cellule du couple préfixe, les deux signes futurs sont aussi fréquents : pas de capacité de prévision, même avec les réponses pour choisir le décodeur. L’accord multi-échelle peut donc être purement mécanique. [Le pilote J+1](../20261215_d1_weekly_relation_age/REPORT.md) a déjà évité ce recouvrement le lundi en finissant le bloc lent un jour avant, mais ce contrôle propose un témoin **à durée égale** : déplacer la fenêtre d’un jour. Ne pas déduire d’indépendance empirique de ce jouet ; le décalage peut aussi changer la pertinence réelle du bloc.

[Protocole avant mesure](PROTOCOL.md) · [Agrégats](metrics.json) · `node check.js`. Aucun prix ou score de marché.
