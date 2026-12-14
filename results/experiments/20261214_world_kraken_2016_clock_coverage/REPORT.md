# WORLD — Kraken : couverture horaire signée en 2016

Les deux interfaces ont répondu HTTP 200 le 14 décembre 2026 à 05:24 UTC. Dans l'heure du 1er décembre 2016 (12h00–13h00 UTC), **88 transactions avec côté** via Trades et **88 transactions** via PostTrade. Trades a effectivement franchi la borne de fin. Le résultat nul de la première minute ne signalait donc pas une absence de données historiques.

**37/88 (42,0 %) rapprochements uniques** avec la clé temps à la microseconde, prix et quantité. Les autres ne sont pas qualifiés. L'égalité des effectifs ne prouve ni l'égalité des transactions ni l'identité des deux horloges. Avant utilisation, distinguer écarts d'arrondi, collisions et divergences d'horloge ; ne pas assimiler publication et réception. Ne pas augmenter la tolérance en présentant l'appariement comme certifié. Aucun modèle, aucun score, aucune donnée réservée ni transaction de compte.

Reproduction : `python world_kraken_2016_clock_coverage.py` (deux requêtes bornées, dépendance locale incluse).
