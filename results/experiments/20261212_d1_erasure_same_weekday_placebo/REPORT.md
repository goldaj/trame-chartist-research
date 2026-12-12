# J+1 : retarder les lettres affaiblit la direction, mais le gain frais reste incertain

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Mêmes modèles gelés et même momentum du jour. Seul le bloc multi-actifs est échangé avec un bloc antérieur ; les deux bras reviennent ensemble à TWIN hors support commun. Le bras frais reproduit exactement les probabilités du rejeu sur les jours admis.

| Retard et support | TWIN | Bloc frais | Bloc retardé | Différence frais − retardé |
|---|---:|---:|---:|---:|
| 7 j, tous les jours (183) | 54,809 % | 57,039 % | 53,146 % | +3,894 pts |
| 7 j, support commun (170) | 55,486 % | 57,917 % | 53,681 % | +4,236 pts |
| 1 j, tous les jours (183) | 54,809 % | 57,608 % | 53,756 % | +3,852 pts |
| 1 j, support commun (175) | 54,991 % | 57,921 % | 53,892 % | +4,029 pts |

Le contraste principal change **21 décisions**. La bande exploratoire mensuelle (six blocs) est **−0,047 à +8,250 points** sur tous les jours ; le témoin décalé à J−7 donne par ailleurs un Brier plus bas. Compatible avec un effet de la fraîcheur sur la direction, sans preuve robuste. J−1 est un contrôle secondaire, pas un moyen de choisir des jours favorables. Ces tests portent sur le même semestre observé et ne valident pas 60 %. Aucun ajustement ni accès à la réserve.

Copier le script du [rejeu ETH](../20261212_valid_erasure_eth_july_recovery/REPORT.md) sous `july_input.py` et relancer exactement sa commande avec le présent `check.py`. Agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun prix, poids, prévision par cas ni ordre.
