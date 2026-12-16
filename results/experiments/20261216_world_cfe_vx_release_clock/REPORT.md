# WORLD — Pour CFE, « demain matin » n’est pas le lendemain UTC

La [page officielle des statistiques quotidiennes CFE](https://www.cboe.com/markets/us/futures/market-statistics/daily/futures) annonce une disponibilité vers **10 h Central le jour de trading suivant**, soit 15 h UTC en période d’heure d’été et 16 h en période d’hiver. C’est une indication actuelle pour le rapport public : **ni une heure de réception mesurée, ni une garantie que l’archive agrégée suive la même cadence depuis 2017**.

Sur 1 259 transitions de séances dans l’extrait épinglé, **272** sautent au moins un jour calendaire. En projetant l’indication officielle sur les dates de la série :

| Jointure fixe à minuit UTC | Origines H+1 avec valeur trop récente | Origines J+1 avec valeur trop récente |
|---|---:|---:|
| Date nominale + 1 jour | 32 834 / 43 728 (75,1 %) | 1 822 / 1 822 |
| Date nominale + 2 jours | 11 187 / 43 728 (25,6 %) | 564 / 1 822 (31,0 %) |

Deux jours après la date nominale, on a aussi une valeur **trop ancienne** à 8 545 origines horaires par rapport à cette même projection. Pour un premier test exploratoire, l’option la plus transparente est un masque prochaine séance + un tampon jusqu’au **premier minuit UTC après cette séance**. Ce tampon ne se substitue pas aux millésimes. Un résultat sous hypothèse d’horloge ne doit pas être promu comme signal validé. Aucun modèle lancé.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Provenance du fichier agrégé](../20261216_world_cfe_vx_volume_interest/REPORT.md).
