# J+1 · Les trois jours qui suivent une annonce BoE ne suffisent pas à 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Source d’horloge UKMPD](../20261214_world_ukmpd_event_clock/REPORT.md). **TWIN 54,521 %**, 1 826 jours 2017–21. La première origine éligible est le premier minuit UTC après le jour de l’événement. Les plafonds supposent de corriger **toutes** les erreurs couvertes, sans nouveau dommage.

| Calendrier réellement daté | Jour suivant : origines / erreurs / plafond | Trois jours : origines / erreurs / plafond |
|---|---:|---:|
| Annonces | 38 / 15 / 55,300 % | 114 / 50 / 57,140 % |
| Conférences | 20 / 10 / 55,063 % | 60 / 30 / 56,139 % |
| Union sans doublon | 41 / 18 / 55,478 % | 123 / 56 / **57,496 %** |

Le décalage placebo à J+7 sur les mêmes 123 origines **en nombre**, mais à d’autres dates, couvre 67 erreurs et donne 58,038 %. Le calendrier qualifié ne concentre donc pas mieux les erreurs que ce témoin, et reste 2,504 points sous la cible même avec des corrections parfaites. Cela exclut ce **périmètre court seul** pour viser 60 %, pas un état macro durable, d’autres événements, ou des variables observables autour des annonces. Aucune surprise chiffrée, aucun fit, aucun score de prévision. Témoin de minuit UTC réussi. Rejeu `python check.py UKMPD_XLSX TWIN_NPZ` ; empreintes contrôlées, réserve fermée.
