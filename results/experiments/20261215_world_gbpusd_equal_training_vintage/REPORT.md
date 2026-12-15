# WORLD · À taille d’entraînement égale, l’avantage du millésime dépend de l’horizon

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Tout est évalué sur **les mêmes 1 989 heures ou 237 séances-ancre de 2021**, pas sur des années différentes. Chiffres de précision équilibrée.

| Entraînement à taille égale | H+1 simple / strict (2 622 cas) | J+1 simple / strict (221 cas) |
|---|---:|---:|
| 2018, début de période | 49,047 / 49,435 % | 48,397 / 50,449 % |
| 2018, fin de période | 49,047 / 49,435 % | 45,481 / 45,887 % |
| 2020, début de période | 48,147 / 47,623 % | 49,402 / 51,549 % |
| 2020, fin de période | 48,378 / 48,632 % | 49,402 / 51,549 % |

- **H+1 :** à taille égale, l’ancien TRAIN est devant les deux prélèvements récents, mais aucune sortie stricte ne dépasse 50 %. L’historique 2020 intégral est à 48,557 % avec le strict. À J+1, 2020 reste en tête et retirer 22 séances du TRAIN 2018 change fortement le résultat suivant le côté de la coupe : **50,449 % vs 45,887 %**.
- Le TRAIN intégral 2018 donne à J+1 un gain strict de **+4,188 points** relativement à son faible témoin, mais **45,887 %** au total, sous 50 %. Son intervalle relatif positif ne suffit donc pas. Sur les quatre variantes à taille égale, aucune borne basse du gain strict sur le témoin simple n’est positive ; aucune borne entre millésimes n’est revendiquée.
- À taille égale, les fenêtres d’apprentissage ne couvrent pas les mêmes calendriers et conditions de quotation. Ce test contrôle le nombre de cas et le calendrier du test, **pas** la composition temporelle du TRAIN. Aucun effet pur de l’ancienneté n’est identifié.

Mêmes archives et empreintes que les deux essais précédents. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_DES_TROIS_ZIP`. Aucun prix ou cas publié, aucune réserve.
