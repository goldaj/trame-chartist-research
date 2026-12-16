# VALID — Volume et analogues réparent des erreurs horaires différentes, mais l’accord ne suffit pas

Rejeu intégral des deux experts gelés, mêmes labels, seuils et heures. Les nombres sont les réparations / nouvelles erreurs face à CUT ; « seul » signifie que l’autre expert conserve la direction originale.

| Type de bascule face à CUT | 2020 | 2021 |
|---|---:|---:|
| Volume seul | 168 / 179 | 374 / 365 |
| Analogue seul | 238 / 221 | 296 / 360 |
| Les deux ensemble | 119 / 109 | 324 / 300 |

**L’oracle exact** avec réponses et CUT inclus donne **62,81 % et 65,16 %** (au lieu de simples bornes). En particulier, les analogues apportent 296 corrections distinctes du volume en 2021, mais les oppositions analogues seuls font perdre 64 bonnes directions nettes si on les suit toutes.

**Le témoin réalisable** qui ne change CUT que si les deux experts s’accordent atteint **56,938 % contre 56,830 %** en 2020 et **54,092 % contre 53,807 %** en 2021. Cela fait 10 puis 24 bonnes directions nettes de plus. Différences historiques descriptives, sans confirmation statistique indépendante. Suivre n’importe quel désaccord donne 56,980 % puis 53,475 %, donc la couverture seule ne résout pas la sélection.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu : `python check.py volume.py analog.py parent.py base.py bornes.json` depuis le dossier contenant `input/`. Aucune prévision individuelle publiée, réserve fermée.
