# H+1 · Les dates réellement ajoutées ne couvrent que huit erreurs par an

Sur les **8 760 cibles gelées** de chacune des deux années, CUT donne **56,830 %** en 2020 et **53,807 %** en 2021. Les 24 cibles manquantes de 2020 sont à la jonction du 25 et du 26 avril dans l'archive, pas imputées. Les heures de marché non appariables restent dans le dénominateur, sans possibilité de correction.

| Support | 2020 : heures / erreurs CUT / plafond | 2021 : heures / erreurs CUT / plafond |
|---|---:|---:|
| Seuil simple | 495 / 203 / 59,141 % | 546 / 271 / 56,907 % |
| Robustesse | 514 / 211 / 59,232 % | 566 / 279 / 56,998 % |
| Première clôture robuste à un autre pas, ou sans seuil | 20 / 8 / 56,921 % | 21 / 9 / 53,910 % |
| Seulement les heures ajoutées hors du seuil | 19 / 8 / 56,921 % | 20 / 8 / 53,898 % |

Même un oracle sans aucune nouvelle erreur sur **toute** la couverture robuste n’atteindrait pas 60 % sur ces années. Les heures vraiment ajoutées représentent huit erreurs par an, et non les 211/279 visibles sur le masque entier. Un changement de pas à l’intérieur d’une heure donne une frontière différente sans forcément donner une nouvelle cible. Ce sont des bornes arithmétiques sans ajustement, pas des résultats prédictifs ; arrêter la déclinaison sur ce lot. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json). Réserve fermée ; seules les statistiques agrégées sont publiées.
