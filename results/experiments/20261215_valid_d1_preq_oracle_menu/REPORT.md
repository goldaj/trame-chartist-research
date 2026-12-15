# VALID J+1 : le biais de vote explique une grande partie du plafond préquentiel

[Protocole](PROTOCOL.md) · [contrôles ajoutés](AMENDEMENT_VOTES_IMBALANCES.md) · [code](check.py) · [métriques](metrics.json) · [scripts amont et cohortes](../20261215_d1_preq_transition_only/REPORT.md). Même paire de scripts amont en entrée. Les dix sorties de deux grammaires sont distinctes et non constantes ; aucune paire n’est strictement opposée.

| Mesure (oracle rétrospectif sauf TWIN) | 2018–19, 730 j | 2020–21, 731 j |
|---|---:|---:|
| TWIN seul | 51,32 % | 56,32 % |
| TWIN + deux modèles figés | 81,77 % | 81,03 % |
| TWIN + deux complets | 82,63 % | 81,19 % |
| TWIN + meilleure paire 2018–19 conservée | 84,95 % | 83,66 % |
| TWIN + toutes les sorties | **87,99 %** | **86,96 %** |
| TWIN + vote fictif toujours hausse | 81,08 % | 78,68 % |
| Oracle total après rotation des votes (médiane) | 88,95 % | 85,44 % |

La paire conservée est Intervalles complet + Volume signé biais. La meilleure paire découverte a posteriori en 2020–21 est Intervalles complet + Volume signé figé, 83,76 %. Cette stabilité de plafond ne constitue pas un signal d’arbitrage. Les modèles softmax votent hausse dans **75,6–97,1 %** et **75,9–95,9 %** des cas, contre **39,2 %** et **49,5 %** pour TWIN. C’est pourquoi un vote toujours hausse, inadmissible comme expert et montré seulement comme témoin, donne déjà un plafond élevé. Les rotations groupées conservent le mois, la décision TWIN et la dépendance de toutes les sorties ; **488/512** égalent ou dépassent le menu en 2018–19, puis **6/512** en 2020–21. Contrôle de sensibilité : en excluant les sorties au-delà de 90 % d’une même décision, l’oracle vaut 87,85 % et 85,23 %. Le résidu positif tardif n’est pas reproduit plus tôt.

Aucune des sorties autonomes ne bat TWIN. Aucun routeur causal n’est testé ici, aucun gain directionnel confirmé. Réserve 2022–2026 fermée.
