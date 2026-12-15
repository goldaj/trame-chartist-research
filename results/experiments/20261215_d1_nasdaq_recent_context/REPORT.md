# J+1 BTC : les rendements Nasdaq ne font pas mieux que l’âge du marché

Dernière séance Nasdaq de date civile **strictement antérieure** à l'origine minuit UTC. Âge médian 1 jour, maximum 4, supports de 366/365 jours identiques dans chaque branche. La fixture du lundi rejette la date américaine du lundi ; marqueur UTC et contrôles de troncature des flux passés. On ne prétend pas disposer d'un journal de réception historique du fichier Nasdaq.

| BA BTC/USD lendemain | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Base prix BTC + âge seul | 59,364 % | 54,868 % |
| + rendements et variation Nasdaq | 54,875 % | 54,615 % |
| + mêmes variables décalées de cinq séances | 56,811 % | 53,491 % |

Le contenu de marché dégrade le témoin d’âge de −4,489 points en 2020 (intervalle [−8,123 ; −1,306]) et −0,254 en 2021. Le témoin âge donne un point 2020 favorable à TWIN ([+0,787 ; +5,025] pour l'écart) mais ne reproduit pas l’avantage en 2021 ; cette comparaison n’isole pas l’âge de la forme BTC. Il serait donc faux d’en attribuer l’avantage 2020 aux rendements Nasdaq ou au calendrier seul. Distinct du [pilote où Nasdaq est lui-même cible](../20261215_world_nasdaq_amplitude_weights/REPORT.md). Aucun accès réserve. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py> <archive-Nasdaq-pré2022>`.