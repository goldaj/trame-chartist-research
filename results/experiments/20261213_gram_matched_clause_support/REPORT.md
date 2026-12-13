# GRAM — un appariement de clauses peut manquer de support

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur 256 couples synthétiques, la rotation conserve exactement **240 ouvertures agrégées**, mais conserve le début (ou l'absence) dans seulement **88 couples (34,38 %)**. Elle change même le statut ouvert/fermé pour 28 couples (10,94 %). L'égalité agrégée n'atteste donc pas l'équivalence du témoin cas par cas.

| Clé d'appariement | Clauses échangeables sur 176 | Paires disjointes au maximum |
|---|---:|---:|
| Début et délai | 176 (100 %) | 88 |
| + comptes des hausses dans chaque flux | 132 (75 %) | 54 |
| + signe d'ouverture du flux A | 84 (47,73 %) | 32 |

Préserver les contraintes utiles peut diviser la couverture par deux. Un vrai test devra déclarer sa couverture appariable et comparer les scores sur cette même cohorte, sans transformer les cas non permutables en nouveaux événements. Ce calcul exhaustif ne rend pas les échanges causaux sur le marché : la définition du témoin opérationnel devra former les groupes avec le passé et n'émettre le token qu'après fermeture. Aucun prix ni score ni réserve. Deux replays exacts : `python run.py`.