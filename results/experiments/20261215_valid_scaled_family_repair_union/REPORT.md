# BTC J+1 : la normalisation diversifie les corrections, le gabarit presque pas

Plafond **rétrospectif** : parmi les prédictions déjà calculées, le sélecteur peut choisir la bonne à chaque date en connaissant la réponse. Les prédictions elles-mêmes ont été rejouées sans modifier leurs seuils, ni entraînement additionnel ni accès à la réserve.

| Menu cumulatif | 2020, 366 j | 2021, 365 j | 731 j | Réparations (union) |
|---|---:|---:|---:|---:|
| TWIN + trois pertes | 59,772 % | 58,987 % | 59,501 % | 23 |
| Ajout des résumés normalisés sans coupe | 64,466 % | 60,899 % | **62,837 %** | **48** |
| Ajout des coupes midi et inverse | 65,111 % | 61,448 % | 63,414 % | 52 |
| Ajout du gabarit naturel | 65,433 % | 61,448 % | 63,564 % | 53 |

Les résumés normalisés ouvrent **25 nouvelles corrections**. Le gabarit naturel n’en ouvre qu’**une**, en 2020, au-delà des témoins. À nombre de branches égal, l’ajout du naturel à « pertes + résumé » plafonne à 63,138 % contre 63,414 % pour l’inverse sur 731 jours ; en 2021 le naturel n’ajoute rien. Rien ne prouve de pouvoir choisir ces réparations à l’avance. Le bon prochain candidat au routage est le **résumé normalisé contre les pertes existantes**, pas un gabarit plus riche simplement parce que son score oracle combiné est plus haut.

Minuit UTC vérifié, mêmes dates et classes sur les deux rejeux, références et compteurs BA/Brier/bascules reproduits. Pas de nouveau score prédictif ; mêmes fenêtres historiques, aucune publication de prédictions individuelles. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <offset/check.py> <amplitude/check.py> <phase/check.py> <offset/metrics.json> <factoriel/check.py> <factoriel/metrics.json>` depuis le miroir.
