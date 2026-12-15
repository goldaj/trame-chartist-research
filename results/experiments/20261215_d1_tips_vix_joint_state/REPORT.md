# D1 · Le couplage taux réel–VIX ne stabilise pas la direction du BTC

| Bras | 2019 (365 j) | 2020 (366 j) |
|---|---:|---:|
| TWIN | 52,218 % | 56,696 % |
| Âge des deux sources | 51,137 % | 56,696 % |
| TIPS 10 ans | 50,875 % | 50,858 % |
| VIX | 52,317 % | 55,109 % |
| Additif | 52,538 % | 49,617 % |
| Interaction des variations | 52,305 % | 50,591 % |
| Interaction avec VIX retardé | 53,070 % | 49,381 % |

En 2020, l'interaction répare 87 jours et en dégrade 82, mais perd **6,105 points de BA** (IC95 % −10,058 à −2,433): un gain en compte brut ne compense pas la dégradation de la classe moins fréquente. En 2019, interaction à peu près identique au repère et sous le témoin. 251/252 dates de marché distinctes derrière les 365/366 origines (les week-ends reprennent la dernière observation); 729 origines TRAIN. Le délai de sept jours par date est un garde-fou, pas une preuve de l’heure de publication historique.

[Protocole](PROTOCOL.md) fixé à `7168dcfeed3edf05c5cbcb9d4b1a89bd2b7d7288`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py TIPS_2010_2020_CSV VIX_CSV TWIN_NPZ`. Précontrôle UTC, rejet d'âge et modification tardive vérifiés. Aucune réserve ni compte utilisé.