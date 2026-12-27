# Transfert horaire du token surprise de la prévision précédente

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/52b3425f6b8cea9f41b51fdbbf82809441c5fd20/results/experiments/20261227_h1_forecast_surprise_feedback_token/PROTOCOL.md). Seize SHA vérifiés, 4333 PRETRAIN S1 2018, 4416 TRAIN correction S2 2018, 2906 DEV 2019. 2 sources gelées, 7 modèles correctifs, 16 bras/rejeux, deux fenêtres. Fixture modification signe futur PASS, aucun pont autour de lacune.

| TEST | LAST | WORD gelé | ERR | SURPRISE | LAG | LAST-SURPRISE | JOINT | CONF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54.907 | 54.049 | 54.907 | 54.907 | 54.907 | 54.907 | 54.907 | 54.907 |
| 2019NovDec | 57.060 | 51.701 | 57.060 | 57.060 | 57.060 | 57.060 | 57.060 | 57.060 |

- Tous les six correctifs ERR/SURPRISE/LAG/LAST-SURPRISE/JOINT/CONF produisent **exactement LAST sur les 2906 origines**, 54,907 % et 57,060 %. Leur token lui-même varie : erreur vs surprise diffèrent 64 et 55 origines sur 1453 par fenêtre ; surprise vs retard 737/742. 
- WORD-FROZEN 54,049 et 51,701, bornes vs LAST négatives. La bonne orientation simple contrôle les décisions même lorsque des informations probabilistes rétrospectives sont présentes. Aucun franchissement utile du seuil, pas de nouveau pouvoir directionnel.
- H+1 confirme le résultat J+1. Le but de retour de vérité est bien atteint temporellement, mais surprise antérieure discrète ne sélectionne pas une meilleure règle. Ne pas retuner cette famille. Aucune promotion, CUT non apparié, réserve fermée, données historiques personnelles sans prix ni prédictions par cas.
