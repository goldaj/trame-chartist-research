# D1-257 TAPEWINTER — douze heures comparables supplémentaires

[Protocole](../../../research/s3r_d1/PROTOCOL_257_TAPEWINTER.md) · [Code](../../../research/s3r_d1/tapewinter_d1_257.py) · [Mesures](metrics.json)

Les blocs de six heures du 17 janvier et 14 février 2019 sont qualifiés, 8 446 puis 4 461 transactions Bitfinex. Concordance simultanée 5/6 puis 2/6 ; témoin une heure de retard 4/5 puis 3/5 ; dernière seconde retirée sans changer ces agrégats. 547 965 octets, deux requêtes bornées, relecture identique. Le trou du 12 décembre n’est pas remplacé ni réessayé.

Cumul **13 heures concordantes sur 24** issues de quatre dates, ce qui ne dit rien sur la prédiction du jour suivant. Ne pas traiter des heures contiguës comme des observations indépendantes. Toujours aucun entraînement, cible, réserve, ni mesure d’heure de réception.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.tapewinter_d1_257 --out out/d1-257`.
