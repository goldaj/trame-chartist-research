# H1 : le gain de token exact dépend surtout de l’accès au dernier token

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json), agrégées par cohorte · [scripts amont et sources gelées](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Les trois scénarios sont notés sur support commun : 17 520 h en 2018–19 et 17 518 h en 2020–21 (deux lignes sans historique complet sous la garde double).

| Cohorte | Délai simulé | Mouvement figé → adaptation | Récurrence figée → adaptation |
|---|---|---:|---:|
| 2018–19 | Aucun | 38,62 → 41,71 % | 38,57 → 41,56 % |
| 2018–19 | 1 h sur les mises à jour | 38,62 → 41,74 % | 38,57 → 41,69 % |
| 2018–19 | 1 h sur les mises à jour et sur le token d’entrée | 37,33 → 37,82 % | 37,63 → 37,87 % |
| 2020–21 | Aucun | 34,22 → 35,05 % | 34,04 → 34,86 % |
| 2020–21 | 1 h sur les mises à jour | 34,22 → 35,24 % | 34,04 → 34,87 % |
| 2020–21 | 1 h sur les deux voies | 33,79 → 34,75 % | 33,86 → 34,53 % |

En 2018–19, retarder le dernier token d’entrée ramène le gain exact de Mouvement de **+3,08 points** à **+0,49 point**, IC apparié par mois **[−0,30 ; +1,35]**. Retarder les mises à jour seules ne suffit pas à observer cette fragilité. Le petit gain 2020–21 persiste sous ces deux gardes, mais le niveau absolu est plus bas. Sur la cohorte ancienne, la perte probabiliste s’améliore encore sous la garde double (1,26476 → 1,23185) ; environ **93 %** de cette baisse vient de l’amplitude conditionnelle, pas du signe. La précision équilibrée de direction de la version complète de Mouvement est **51,22 %** sous la garde double sur 2018–19 et **52,04 %** sur 2020–21 ; ni l’essai nominal ni les gardes ne font apparaître un avantage directionnel sur CUT.

Contrôle par mutation : cible 12 modifiée, premier changement de prévision pour la cible 13 en nominal et avec garde des poids seule ; cible 14 sous garde double. Aucune modification par les poids avant 14 sous les deux gardes. La fixture a vérifié la causalité du délai, pas une latence de la place. Les données de forme OHLCV restent nominales ; cet essai ne mesure pas leur réception. Pour aller vers le direct, instrumenter l’heure réelle de réception du dernier token et répéter le test sur cette horloge. Réserve 2022–2026 fermée.
