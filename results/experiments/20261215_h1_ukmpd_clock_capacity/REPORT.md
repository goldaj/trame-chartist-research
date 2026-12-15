# H+1 · Une journée après BoE couvre un quart de l’écart vers 60 %, même avec les réponses

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Horloge UKMPD](../20261214_world_ukmpd_event_clock/REPORT.md). CUT **55,714 % sur 43 800 origines**. Borne de début optimiste : première origine horaire strictement après la fin mécanique de mesure standard. Ni prix de surprise ni heure de réception prétendue.

| Heures après la borne | Origines couvertes, union | Erreurs CUT couvertes | Plafond sans dommage | Témoins ±7 jours |
|---|---:|---:|---:|---:|
| 3 | 143 | 59 | 55,850 % | 55,870–55,886 % |
| 12 | 512 | 237 | 56,254 % | 56,244–56,282 % |
| 24 | 1 004 | 475 | **56,799 %** | 56,718–56,756 % |

Le meilleur plafond du lot est **+1,085 point**, soit **25,3 % de l’écart** à combler. Même la version optimiste sur 24 heures ne suffit donc pas seule, et l’excès sur le témoin n’est que de 0,044–0,081 point. L’activation naïve par l’heure immédiatement entamée de l’événement ne recouvre que 987 origines à 24 heures et mélange heures où la réaction n’est pas calculable. Rien ici ne permet d’attribuer causalement les erreurs à la BoE ; le test élimine seulement une stratégie concentrée sur ces fenêtres et cette source. UTC vérifié, aucun ajustement ni accès à la réserve. `python check.py UKMPD_XLSX CUT_NPZ`.
