# BTC H+1 — la pile d’annulation ne passe pas le témoin permuté

[Protocole](PROTOCOL.md) arrêté au commit `0a22e0c3d88ff730a2c1459c588d6dffc0a5ed44` avant ajustement. 17 517 heures TRAIN 2017–18, score sur 8 760 heures de développement en 2019, labels conformes aux clôtures. Pas de score calculé sur 2020/21 avec cette variante et pas d'accès à la réserve 2022–26.

| Bras | Balanced accuracy | Réparations / dégradations vs CUT | Borne inf. 95 %, pp vs CUT |
|---|---:|---:|---:|
| CUT | 57,282 % | — | — |
| Comptage statique | 57,105 % | 311 / 318 | −0,524 |
| Annulations en pile | 56,578 % | 355 / 409 | −1,136 |
| Paires brutes, sans cascade | 56,677 % | 368 / 413 | −1,081 |
| Pile, lettres permutées par heure | 57,276 % | 315 / 307 | −0,374 |

Les annulations en cascade fonctionnent sur la fixture mais dégradent le score face aux paires brutes (−0,098 point) et au témoin permuté (−0,698). Le dernier est presque à égalité avec CUT sur cet échantillon ; cela ne valide pas un signal. **Aucune promotion.** Méthode et résultats ne réévaluent pas indépendamment CUT.

[Code](run.py) et [métriques](metrics.json), deux exécutions byte-identiques. SHA-256 code : `70e74d887685937a74d9dcfd0ad02dd16123029ac0b6111403283bbe9f884a55`, métriques : `59087df7ba56da996c15eb9d0357036b91c136b1fc8444aff20ee68ed0bc74f4`. Pas de prix ni de poids individuels republiés.
