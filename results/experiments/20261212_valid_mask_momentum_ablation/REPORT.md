# J+1 : le masque n’apporte pas de gain établi au momentum

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Rejeu sur les mêmes 179 j TRAIN et 183 j MONITOR 2021 que le [pilote précédent](../20261212_d1_partial_rank_missing_venue_pilot/REPORT.md). Les scores conjoints reproduisent ses résultats ; le momentum seul ne change aucune direction après injection des trous.

| Bras | Historique | Stress (43 jours masqués) |
|---|---:|---:|
| TWIN | 54,809 % | 54,809 % |
| Momentum seul | 56,388 % | 56,388 % |
| Masque seul | 54,282 % | 54,240 % |
| Momentum + masque | 56,429 % | 56,956 % |

Sur l’historique, le masque ajouté échange deux décisions : une correction et une erreur supplémentaire par rapport au momentum seul. Le gain de précision équilibrée est **+0,042 point**, avec bande exploratoire appariée de **−1,596 à +1,630 points** par mois. En stress artificiel, une seule décision sépare les deux bras. Le masque seul n’améliore pas TWIN. Ne pas promouvoir le masque : le niveau du témoin vient pour l’essentiel du momentum. Le momentum historique lui-même ne constitue pas un gain indépendant validé (bande TWIN de −0,037 à +3,836 points, six blocs) ; une extension chronologique sans réajustement serait un meilleur contrôle qu’un nouveau réglage sur 2021.

Même invocation et étapes que le [pilote](../20261212_d1_partial_rank_missing_venue_pilot/REPORT.md), avec le `check.py` ci-joint. Les cinq bandes `IC` sont momentum/TWIN, masque/TWIN, conjoint/TWIN, momentum/TWIN (doublon technique), conjoint/momentum. Agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun prix, poids, cas, accès à la réserve ni ordre.
