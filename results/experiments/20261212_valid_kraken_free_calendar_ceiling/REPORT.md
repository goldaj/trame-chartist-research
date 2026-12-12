# Kraken Spot : les jours publics qualifient le capteur, pas une couverture suffisante

[Protocole](PROTOCOL.md) · [Code](check.py). Sur le support de CUT **43 800 origines, BA 55,714 %**, on a projeté le calendrier d'accès [Tardis Kraken](https://docs.tardis.dev/historical-data-details/kraken) (premier jour UTC par mois, de juillet 2019 à décembre 2021). Aucune nouvelle donnée Kraken téléchargée pour ce calcul et aucun fit. Les cases « plafond » supposent que toutes les données horaires existent, que l'on trouve a posteriori et corrige toute erreur utile sans nouvel échec.

| Disponibilité hypothétique | Origines | Erreurs CUT corrigeables maximales | Plafond seul | Plafond en ajoutant l'ancien pool, sans recouvrement |
|---|---:|---:|---:|---:|
| 24 h par jour gratuit | 720 (1,64 %) | 320 | 56,444 % | **57,927 %** |
| 01–22 h UTC | 660 (1,51 %) | 294 | 56,385 % | **57,868 %** |

Le simple calendrier laisse donc **au moins 2,073 points** à trouver jusqu'à 60 %, même avec le [pool précédent](../20261211_valid_frozen_pool_bottleneck/REPORT.md) et avec ses corrections supposées toutes distinctes. En pratique les corrections se recouvrent possiblement, tout flux n'est pas reçu à temps et les quantités sont incertaines. **Ce n'est pas un plafond de Kraken lui-même**, d'un modèle que l'on aurait testé ici ou de sa généralisation hors des jours gratuits. Les échantillons restent utiles pour mesurer la réception, comparer REST et WebSocket et décider si une collecte **continue** qualifiée vaut le travail. Ne pas traiter les 30 jours gratuits comme 30 mois d'historique, ni remplir les autres dates.

Rejouer `python check.py` avec le repère épinglé, un seul fil CPU. Pas de données 2022–26, aucun prix ou décision par origine publié.