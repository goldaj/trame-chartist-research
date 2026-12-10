# WORLD · Quatre archives IPC récupérées, douze éditions testables
Le corpus passe de **56 à 60 éditions**, avec **46** transitions TRAIN et **12** transitions MONITOR (contre 43 et 7). Les quatre archives du BLS sont marquées comme rééditions. Pour [février 2019](https://www.bls.gov/news.release/archives/cpi_02132019.htm) et [décembre 2021](https://www.bls.gov/news.release/archives/cpi_12102021.htm), la note concerne une phrase. Pour [janvier 2021](https://www.bls.gov/news.release/archives/cpi_01132021.htm) et [février 2021](https://www.bls.gov/news.release/archives/cpi_02102021.htm), elle identifie des séries des tableaux 2 et 6. Le test retient uniquement les chiffres du tableau 1, non mentionnés dans ces corrections, et ne prétend pas disposer des fichiers originaux. Leur disponibilité est retardée au minuit local suivant la date de réédition ; aucune utilisation au moment initial de l’annonce.

| Prédire la composante dominante de l'édition suivante | Exactes / 12 | Perte en bits |
|---|---:|---:|
| Fréquence historique | 1 | 2,264 |
| Signe du titre précédent | 1 | 2,505 |
| Signe et leader de l'édition précédente | 3 | 2,562 |
| Signe et leader décalé d'une édition supplémentaire | 4 | 2,606 |

Le modèle à fréquence seule donne les probabilités les moins mauvaises. Les 3 ou 4 succès des variantes ne prouvent pas de gain : leurs probabilités sont pires et douze cas sont trop peu nombreux. La composition demeure une information qualitative **observée après publication**, pas une prévision supérieure, un résultat BTC ou une approximation des chiffres de consensus. Aucun changement de référence.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_cpi_complete.py) · [Agrégats, sources et empreintes](metrics.json). Deux exécutions identiques. Conserver les 56 archives qualifiées historiques dans `printtime_sources` et passer le dossier des quatre HTML épinglés (nom du fichier = date MMJJAAAA + `.htm`) en argument. Aucun fichier brut redistribué, aucune réserve 2022–26.
