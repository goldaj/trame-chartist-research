# WORLD : le fixing GLD peut être celui du matin, pas celui de l’après-midi

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [comptes](metrics.json).

Dans le [10-K GLD 2021](https://www.sec.gov/Archives/edgar/data/1222333/000119312521340496/d121499d10k.htm), le fonds utilise le dernier fixing LBMA approprié si le PM n’est pas publié à midi New York. Le [10-Q arrêté au 31 décembre 2021](https://www.sec.gov/Archives/edgar/data/1222333/000119312522032666/d274756d10q.htm) atteste que les **31 décembre 2019, 2020 et 2021**, la valorisation a utilisé le **fixing AM**, sans enchère PM. Le même champ de valorisation représente donc parfois deux références différentes ; il ne remplace pas le cours négocié de GLD.

Les heures [d’ouverture des enchères](https://www.lbma.org.uk/prices-and-data/lbma-precious-metal-prices) sont 10 h 30 et 15 h à Londres. Le PM nominal commence à 10 h New York la plupart du temps en 2021 mais à **11 h** sur **15 jours de semaine** : 15–26 mars et 1er–5 novembre. Contrôle du calendrier : [UK Hydrographic Office](https://assets.publishing.service.gov.uk/media/61a798a2e90e070440c8bb5c/Information_regarding_the_dataset_on_estimated_sunrise_and_sunset_in_the_UK.pdf#page=2) et [NOAA](https://www.weather.gov/media/mdl/SHEF_CodeManual_5July2012.pdf#page=116). Ces horaires sont des **débuts** d’enchère, pas l’heure de publication finale ou d’arrivée du prix. Fin décembre, remplacer PM par AM change l’heure nominale de **4 h 30**.

Dans WORLD, garder `type_fixing` (AM, PM, antérieur, inconnu), heures théoriques et reçues séparées, prix négocié et valorisation séparés. En H+1, ne pas remplir à l’heure théorique du PM si la source ne prouve qu’une date. Pas de valeur LBMA redistribuée ni de score calculé, réserve fermée.
