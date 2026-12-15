# VALID : la fréquence récente n’explique pas tout le gain de 2018–2019

[Protocole](PROTOCOL.md) · [code](check.py) · [métriques](metrics.json) · [cohortes et scripts amont](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Même paire de scripts amont et même commande que pour la réplication H1.

Mouvement, top-1 exact :

| Prévision | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquences de classes seules (EMA) | 36,32 % | 32,72 % |
| Modèle figé | 38,62 % | 34,22 % |
| Figé × fréquences des quatre classes | 39,49 % | 34,45 % |
| Figé × fréquences d’amplitude seulement | 38,65 % | 34,89 % |
| Adaptation du biais seulement | 40,76 % | 35,03 % |
| Adaptation complète | **41,71 %** | **35,05 %** |

Contraste principal prévu en 2018–19 : complet moins figé × quatre fréquences, **+2,21 points**, IC apparié par mois **[+1,38 ; +2,92]**. Écart secondaire analogue pour la récurrence : +2,16 [1,28 ; 2,95]. En revanche, la version complète ne dépasse l’adaptation du biais que de 0,94 point pour le mouvement en 2018–19 et de 0,02 en 2020–21. Une mise à jour des poids de forme n’a donc pas établi un gain stable par rapport à ce témoin plus léger. Ces tests touchent le **token exact**, pas un avantage directionnel confirmé. Prochain comparatif pertinent : adaptation du biais face à adaptation du reste à budget et historique strictement identiques, avec contrôle d’une refonte de la fréquence du token par régime. Pas d’accès à 2022–2026.
