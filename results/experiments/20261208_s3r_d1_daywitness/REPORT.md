# D1-448 DAYWITNESS

Tester la même idée de [première touche](../20261208_s3r_exotic_orderwitness/REPORT.md), cette fois sur la journée Bitstamp UTC et ses 24 heures. Les 1 826 jours 2017–21 sont complets et réconciliés exactement sur ouverture, haut, bas et clôture. Les deux barrières sont connues en amont : clôture de la veille ± la moitié de son amplitude.

- 145 jours sur 1 826 (7,94 %) touchent les deux barrières après une ouverture à l'intérieur : ordre inconnu à l'échelle jour.
- 137 de ces 145 (94,48 %) sont résolus à l'heure : 70 haut d'abord, 67 bas d'abord. Huit restent ambiguës dans la première heure touchée.
- Parmi les 137 cas résolus, les seules clôtures horaires donnent le bon premier côté 82 fois, le côté opposé 42 fois (30,66 %), et ne voient aucune touche 13 fois (9,49 %).

Le champ ajouté est donc réellement nouveau. Il ne prouve aucun gain de prévision. Si une future règle ne changeait les décisions de TWIN que pour les 137 journées résolues, même 137 corrections parfaites dans la classe la plus rare (843 cas documentés dans le journal d'audit) vaudraient au plus 137/(2×843) = 8,13 points de précision équilibrée, soit 62,65 % en partant de 54,52 %. C'est une borne généreuse de couverture, pas un score, et elle ne s'applique pas à un modèle qui utiliserait aussi des champs hors de ces journées. Aucun label directionnel n'a été lu pour ce calcul.

[Protocole avant examen](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/daywitness_d1.py). Fixtures et deux agrégats identiques. Réserve 2022–26 fermée, aucun ordre, aucun entraînement, aucune heure de réception déduite.

Commande : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/daywitness_d1.py daily448/a`, répéter avec `daily448/b`.
