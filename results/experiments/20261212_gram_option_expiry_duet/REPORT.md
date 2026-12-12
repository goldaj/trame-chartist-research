# Les deux échéances des options ferment des phrases distinctes

[Protocole](PROTOCOL.md) · [Code](check.py) · [Sources/qualification](../20261212_h1_deribit_option_trades/REPORT.md). Trois journées fragmentaires avant 2022, toutes les fenêtres synchronisées par réception. Les options expirant à la date du trade sont écartées : 235 exécutions. Les deux horizons avaient au moins une exécution dans chacune des 72 heures ; un signe nul reste distinct d'une absence.

| Armement sur opposition, fermeture sur accord | Phrases émises | Sur le support commun |
|---|---:|---:|
| Échéances synchrones | 19 sur 72 h | 18 sur 69 h |
| Voix longue retardée d'une heure | – | 15 sur 69 h |

Dans les 69 heures communes, **6 heures de fermeture** coïncident et **3 tokens** seulement ont la même heure, le même signe et la même durée. Sur le bras frais complet, 16 phrases se ferment en une heure, 3 en deux heures, aucune en trois. Les fixtures vérifient que l'arrivée d'un accord tardif ou un trou ne ressuscitent pas un état, et que deux séquences avec mêmes signes agrégés peuvent être séparées. Cette différence de découpage ne démontre ni capacité de prévision, ni position nette des intervenants. Avant un backtest, élargir le lot de dates et ajouter un témoin désynchronisé préservant la cadence. Aucune variation du registre canonique.

Réexécution : `python results/experiments/20261212_gram_option_expiry_duet/check.py RÉPERTOIRE_DES_TROIS_GZIP`. Aucun prix, événement individuel ou donnée du bot publié.