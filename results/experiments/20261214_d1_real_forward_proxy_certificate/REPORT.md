# J+1 · Le proxy réel 5–10 ans ne couvre pas assez d'erreurs après contrôle d'arrondi

Le scénario de disponibilité laisse **11 jours certifiés** sous une opposition du proxy réel à son résidu nominal moins réel, contre **104** avant garde. Le contraste robuste avec le proxy nominal a un seul jour, déjà compris dans les onze, et aucun avec le Δ10 réel. Retarder toutes les horloges de 24 h préserve le nombre de jours mais n'en conserve **qu'un seul en commun** pour le groupe des onze. Aucun horaire réel n'est déduit de cette simulation.

Même en réparant toutes les erreurs TWIN accessibles, le plafond sur les **365 jours 2021** n'est que **57,075 %** pour les onze jours du premier scénario (5 erreurs) et **57,356 %** pour le témoin (6 erreurs). Le contraste naïf, bien plus large mais sensible à l'arrondi, aurait donné **66,876 %** et **68,000 %**. Ce sont des plafonds oracle, pas des résultats ajustés. TWIN local **55,698 %** inchangé.

Le proxy reste une combinaison de taux *par*, et son résidu contient le réel avec un signe moins : l'« opposition » n'atteste pas un signal macro indépendant. Pas de preuve de millésime ni de réception ; trois fixtures UTC passées, aucune réserve ni sortie par jour publiée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
