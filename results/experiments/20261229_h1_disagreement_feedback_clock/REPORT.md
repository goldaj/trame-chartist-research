# Feedback des désaccords H+1 : transfert de J+1

[Préenregistrement 3be989b6](https://github.com/goldaj/trame-chartist-research/commit/3be989b62e70125a57780dab47ad532c338b8a44) · [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). Aucun accès à 2022–26.

**Résultat important :** l'hypothèse n'est pas testable avec une exposition suffisante sur ces deux experts à H+1. TRAIN 4 215, CAL 4 416 heures, mais seulement **6 désaccords en CAL**. Les deux experts ne divergent ensuite que 4 fois puis 2 fois sur 1 335 origines chacun. Le seuil fixé d'avance de 12 désaccords par cellule ne s'active jamais, même en mode online. Les dix sélecteurs reproduisent exactement LAST, sans une seule décision différente.

| Fenêtre | Origines | Désaccords | Référence LAST | COUNT8 | GLOBAL/E1/E2/BAG2/SECOND/LAG2/HOUR2/INVERSE/ONLINE | Oracle |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1335 | 4 | 54,954 % | 55,268 % | 54,954 % | 55,268 % |
| 2019NovDec | 1335 | 2 | 57,019 % | 57,022 % | 57,019 % | 57,096 % |

L'oracle lui-même est structurellement insuffisant : 55,268 puis 57,096 %, alors même que la sélection connaîtrait le futur. Ce constat est particulièrement utile pour ne pas consacrer de nouvelles recherches au réglage de cette famille LAST/COUNT8 : même un arbitre parfait ne permettrait pas 60 %. COUNT8 corrige 4 cas sans dommage en août-septembre (borne +0,078 pp), 1 réparation et 1 dommage en novembre-décembre (borne -0,149 pp). Aucun transport robuste.

Il ne serait pas fondé d'en déduire que le feedback en ligne est inutile en général ; ici le problème est en premier lieu l'absence de décisions alternatives. J1 disposait d'une capacité oracle très supérieure, mais n'avait pas démontré de sélection robuste. Échelle horaire : rechercher d'abord une source de décisions réellement distinctes avant de tester un arbitre, pas abaisser la garde au vu de ces scores.

**Tests** : 16 SHA, 1093 états ternaires, 364 préfixes des experts et 88 préfixes de feedback, 4/4 BA parent reprises exactement (écart max 0), deux replays JSON identiques (2,046 et 2,050 s), SHA-256 du résultat local b380fa2763ce975c7aba6fc60fc7841241e1b34bebf5f53aeaf0bd918e4623de. L'historique événementiel redémarre vide chaque TEST ; tables CAL gelées sauf états online après retour vrai, aucun remplissage des trous. 24 scores (4 reprises et 20 nouveaux), 2 plafonds. Une première commande n'a pas démarré faute de /usr/bin/time ; relance avec time du shell réussie, aucune modification du protocole. Un seul thread CPU, code et agrégats, pas de prix/previsions par cas. Pas de validation confirmatoire, CUT gelé seulement descriptif si vecteurs exacts absents.
