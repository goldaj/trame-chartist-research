# Transfert H+1 du vote directionnel par rang de volume

Protocole préenregistré avant calcul, 16 SHA, deux replays identiques et 376 préfixes. 768 fixtures dont256 volumes égaux,180 votes différents sous réversion,49 signatures dans les motifs contrôlés : parité avec D1. TRAIN 4 323, S2 non utilisé 4 416, deux fenêtres DEV de 1 443 heures ; aucun prix ou décision de la réserve.

| Bras | Août–sept. BA % | Borne vs LAST (pp) | Nov.–déc. BA % | Borne vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 55,099 | 0,000 | 56,902 | 0,000 |
| COUNT8 | 55,381 | 0,000 | 56,764 | -0,349 |
| VOTE | 55,099 | 0,000 | 56,902 | 0,000 |
| REVERSED | 54,846 | -0,797 | 56,596 | -1,106 |
| MAX | 55,099 | 0,000 | 56,902 | 0,000 |
| MIN | 55,099 | 0,000 | 56,902 | 0,000 |
| JOINT-COUNT | 55,397 | -0,130 | 56,354 | -0,970 |
| JOINT-REVERSED | 54,841 | -1,034 | 56,638 | -1,378 |
| LAG-VOTE | 54,964 | -0,837 | 56,940 | -0,586 |
| ROUTER | 55,099 | 0,000 | 56,902 | 0,000 |

Les votes réel/réversé diffèrent sur 432 puis470 origines ; les signes de volume maximum/minimum sont opposés sur758/684. Malgré cette diversité de codes, VOTE, MAX, MIN et ROUTER reproduisent chaque décision de LAST dans les deux fenêtres (55,099/56,902 %), y compris le routeur actif sur plus de la moitié de la première fenêtre. JOINT-COUNT 55,397 (8 réparations/4 dommages, borne −0,130 vs LAST et −0,308 vs COUNT8), puis56,354 % (2R10D). LAG-VOTE 56,940 sur la seconde fenêtre (23R23D) n'est pas supérieur avec une borne positive. REVERSED et JOINT-REVERSED sous LAST. Le résultat D1 2017 de réversion ne se transporte pas. Aucun bras nouveau ne présente de borne strictement positive vs LAST et COUNT, aucun 60 % confirmé. Score CUT gelé 55,308 % sur dates distinctes, non apparié. Les codes supplémentaires ne créent pas automatiquement une diversité des décisions ; examiner des caractéristiques indépendantes plutôt que la seule pondération.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). 20 évaluations non indépendantes, données brutes et prédictions par origine non publiées.
