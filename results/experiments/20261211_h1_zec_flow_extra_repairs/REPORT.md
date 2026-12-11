# H+1 · Le flux ajoute des corrections possibles, mais les témoins en ajoutent davantage

Union exacte sur **43 800 origines**. Les trois votes prix antérieurs donnent un [oracle à 59,288 %](../20261211_h1_btc_zec_selector_exact/REPORT.md). Ajouter **un seul** des bras gelés du [test du flux ZEC](../20261211_h1_zec_flow_conflict/REPORT.md) :

| Bras ajouté | Corrections uniques en plus | Plafond a posteriori |
|---|---:|---:|
| Flux frais | 847 | 61,224 % |
| Signe du corps | 1 095 | 61,781 % |
| Flux retardé | 983 | 61,534 % |

Pour le flux frais, 736 des 847 ajouts sont hors du filtre de conflit d’échelles BTC précédent. L’oracle garde toutes les bonnes directions en connaissant la cible : **aucun score prédictif à 60 %**. Le flux frais n’est pas le meilleur réservoir de corrections : les témoins, pourtant sous CUT en utilisation directe, offrent plus d’occasions à l’oracle. Le seuil n’est donc plus mathématiquement exclu par cette seule famille élargie, mais on n'a pas trouvé comment sélectionner ses corrections avant la cible. Pas de promotion ni entraînement de routeur sur cette observation.

Deux rejeux identiques, références et origines égales au cas près ; seules les sommes sont publiées. [Protocole](PROTOCOL.md) · [Code](oracle.py) · [Agrégats](metrics.json). Le code prend les deux scripts `replay.py` référencés après les deux dossiers d'archives ; aucun accès à la réserve.
