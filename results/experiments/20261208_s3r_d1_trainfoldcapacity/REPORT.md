# D1-633 TRAINFOLDCAPACITY : 1 402 origines internes possibles avec un an de recul
Les **1 827 jours UTC** enregistrés avant 2017 contiennent chacun 24 heures distinctes ; 1 805 cibles de clôture sont admissibles après amorce et coupure stricte (23 janvier 2012 au 31 décembre 2016). Un jour complet dans ce CSV ne prouve ni la présence de transactions à chaque heure ni l'éligibilité des données externes. Aucun prix, signe de cible ou vecteur de prévisions chargé ; couverture temporelle seulement.

| Minimum de cibles de fit passé | Plis mensuels internes | Cibles évaluables | Début |
|---|---:|---:|---|
| 90 | 55 | 1 675 | juin 2012 |
| 365 | 46 | 1 402 | mars 2013 |
| 730 | 34 | 1 037 | mars 2014 |

Embargo strict de 20 jours. Ces nombres ne sont pas des nombres de cas indépendants. D1-631 n'avait pas trouvé les vecteurs TRAIN : l'audit montre qu'on peut essayer d'en calculer à partir des bougies déjà épinglées avant 2017. Prochaine vérification : reconstruire un petit noyau de modèles OHLCV dont les caractéristiques, l'ajustement et la référence sont causalement disponibles dans chaque pli interne. Ni seuil de compétence ni preuve J+1 ici.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/trainfoldcapacity_d1.py) · [Métriques](metrics.json). Deux exécutions identiques (0,32 s, 0,33 s). `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/trainfoldcapacity_d1.py OUT`. Aucun prix publié ni validation réservée ouverte.
