# GRAM · Préparer des tokens relatifs entre deux actifs réellement synchrones

[Coupe relative](../20261211_gram_relative_quote_stable_normalized_leader/REPORT.md) et [source ETH/USD](../20261211_world_d1_bitfinex_ethusd/REPORT.md). Les deux flux sont alignés à la **même clôture UTC** sur 32 dates consécutives ; tout trou disqualifie l'origine, sans plus proche voisin ni prix synthétique. Chaque échelle de volatilité est la médiane des 24 rendements absolus **précédant** le rendement à normaliser. Un dénominateur nul reste absent ; ne pas lui attribuer une force artificielle.

Fixture : le ratio et le leader normalisé se dissocient au bon instant. Multiplier les prix cotés par des constantes positives distinctes ne change ni les rendements, ni le token, ni la fermeture. Le rendement du ratio reconstitué est exactement la différence des deux rendements à l'erreur numérique près ; les deux valeurs de prix ne sont pas trois sources. Les clips bornent l'échelle enregistrée, pas la décision du signe.

Témoins de marché prévus : BTC seul, ETH seul, deux blocs additifs, ratio brut seul, lien relatif et normalisation, puis indicateur/masque de fermeture. Les 207 origines ETH disponibles dans TRAIN ne sont pas 207 fermetures ; si moins de 40 occurrences, **ne pas ajuster de branche à la fermeture**, mais un test continu distinct est possible. Même cible Bitstamp, références et origines, aucun fit ni réserve sur ce cycle.

[Code et fixtures](../../../research/trame_parallel/gram_paired_asset_causal_token.py) · [Métriques](metrics.json). Deux sorties identiques.
