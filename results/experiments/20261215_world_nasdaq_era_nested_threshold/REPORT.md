# Nasdaq : le changement d’époque ne se résume pas à un seuil fixe

Comparé au modèle entraîné en 2014–18, le modèle entraîné en 2005–09 rend **66 prévisions nettes de plus pour la classe minoritaire en 2020**, mais **73 de moins en 2019 et 24 de moins en 2021**. Le contrôle des totaux confirme que c’est la même classe d’une année à l’autre (313 cas de minorité sur 757). Aucun nom « hausse » ou « baisse » n'est déduit.

Un déplacement fixe du seuil sur un même ensemble de scores ne change les prédictions que dans un sens. Or les compteurs imposent au moins **66 bascules vers la minorité et 97 vers la majorité**, donc au moins **163 prévisions différentes** entre les modèles. **Au moins 66 décisions** échapperaient à tout changement unidirectionnel du seuil global, indépendamment du recouvrement individuel. Il s’agit de bornes, pas des nombres mesurés par date.

Ce contrôle ne dit pas si un seuil évoluant de façon causale pourrait expliquer une partie du changement, ni si une modification de classement est exploitable. Il écarte seulement l’explication d’une translation fixe. Un test discriminant devrait distinguer classement et seuil avec des marges réellement disponibles, sans choisir le régime après coup. Pas de score BTC, ni réserve. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs ../20261215_world_nasdaq_era_class_balance/metrics.json`.
