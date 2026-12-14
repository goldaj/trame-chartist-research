# H+1 · La volatilité propre à ETH ne sélectionne pas mieux les directions
Protocole préalable eea767e46820ae21a1ac393377385acd1141c1fb. 8 538 h TRAIN (2020) et 8 581 MONITOR appariées (2021), 178 replis CUT sur 8 759. Deux fenêtres de 12 h successives toutes clôturées avant origine ; régression de vol indépendante ajustée exclusivement en TRAIN, bêta log-vol 0,700. BTC/USD et ETH/USDT restent des prix distincts, pas une explication causale.

| Décodeur | BA complète |
|---|---:|
| CUT gelé | 53,813 % |
| Socle des signes | 53,311 % |
| + dispersion BTC et résidu ETH | 53,400 % |
| + interactions du résidu | 53,594 % |
| Même modèle avec dispersion et résidu retardés | 53,197 % |

Le signe du résidu diffère de sa propre fenêtre précédente dans 2 794 heures. Le bras interactif fait 168 réparations, 186 erreurs nouvelles ; delta mensualisé vs CUT [−0,666 ; +0,306] pp, vs sans interaction [−0,048 ; +0,442] pp, vs retard [−0,111 ; +0,902]. Aucun des trois contrôles établit un gain. Pas de nouveau seuil, données unitaires ni réserve.
