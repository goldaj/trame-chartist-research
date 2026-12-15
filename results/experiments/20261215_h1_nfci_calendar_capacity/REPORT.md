# H+1 · Les premières heures NFCI n’offrent pas de passage démontré à 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 260 éditions de groupe avant 2022, heure conventionnelle validée dans [WORLD](../20261215_world_nfci_release_calendar/REPORT.md), aucune valeur de série. CUT **55,714 %** sur **43 800** cas. L’oracle corrige toutes les erreurs dans la fenêtre sans en introduire.

| Fenêtre | Origines / erreurs | Plafond aux vraies dates | Plafond décalé de 24 h | Origines prématurées si mercredi forcé |
|---|---:|---:|---:|---:|
| 3 h | 780 / 370 | 56,561 % | 56,545 % | 111 |
| 12 h | 3 120 / 1 394 | 58,891 % | 58,917 % | 444 |
| 24 h | 6 240 / 2 747 | 61,983 % | 62,097 % | 888 |

À 12 h, même l’oracle ne permet pas 60 %. À 24 h, il faudrait récupérer **68,37 % du poids des erreurs couvertes sans aucun dommage** ; la moitié donnerait 58,849 %. Le décalage d’un jour fait légèrement mieux à 12 h et à 24 h. Le mercredi forcé est un témoin explicite d’anticipation, **pas** un bras admissible pour une valeur publiée le jeudi ; sur 37 semaines, il aurait activé 24 origines trop tôt dans la plus grande fenêtre.

Le garde H+1 a été exécuté. Aucun résultat de prévision, aucune valeur révisée ou future, et aucune donnée individuelle publiée. L’horloge est étayée par la convention producteur, non par un délai de réception mesuré. Rejeu `python check.py release_dates_221.txt CUT_NPZ`.
