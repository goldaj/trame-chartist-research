# H1-380 XORCLOCK — qualification artificielle de la fusion des entrées

[Protocole](../../../research/s3r_exotic/PROTOCOL_380_XORCLOCK.md) · [Code](../../../research/token_grammar/xorclock_h1.py) · [Mesures](metrics.json)

| Monde artificiel | Moyenne des deux prévisions isolées | Token conjoint |
|---|---:|---:|
| Aucun signal | 50 % | 50 % |
| Signal du prix seul | 75 % | 75 % |
| Signal dans l'interaction seulement | 50 % | 75 % |
| Interaction inversée hors apprentissage | 50 % | 25 % |

2 048 TRAIN et EVAL par monde, taux construits exactement. Le décodeur voit le bon millésime à sa disponibilité, pas avant ; prolonger ou modifier le futur ne change pas le token d'un segment encore ouvert. Deux relectures identiques. Ce contrôle différencie fusion en amont et aval et montre le danger d'un changement de régime, mais ces pourcentages sont **entièrement artificiels** : aucun modèle BTC, source marché ni réserve ouverte. Suite D1 : qualifier l'archive ADS avant un test réel.
