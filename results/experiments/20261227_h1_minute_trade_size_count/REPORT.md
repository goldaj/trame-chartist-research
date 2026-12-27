# H+1 · Nombre et taille des transactions minute

[Protocole avant calcul](PROTOCOL.md). 1405 TRAIN, 1382 DEV 2019, six bras. 4 archives M1 (174937 minutes présentes) et 4 fichiers H1 natifs vérifiés ; exclusion commune de 137 origines pour lacunes, warmup ou volume, dernière minute inutilisée, segments DEV 265/259/858. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Changements | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 56.592 % | 56.585 % | 0.000 | 0.000 | 0 | 0 / 0 |
| VOLUME | 56.592 % | 56.585 % | 0.000 | 0.000 | 0 | 0 / 0 |
| COUNT | 56.592 % | 56.585 % | 0.000 | 0.000 | 0 | 0 / 0 |
| SIZE | 56.592 % | 56.585 % | 0.000 | 0.000 | 0 | 0 / 0 |
| JOINT | 56.592 % | 56.585 % | 0.000 | 0.000 | 0 | 0 / 0 |
| LAG | 56.150 % | 56.078 % | -0.442 | -1.524 | 77 | 35 / 42 |

**Conclusion** : VOLUME, COUNT, SIZE, JOINT donnent le même BA 56,592 % que LAST (voir changements exacts). LAG 56,150 %. Les deux composantes de l'activité, calculées sur trades agrégés et non ordres individuels, ne produisent pas de gain directionnel établi. Ne pas déduire une identité ou intention de trader. Unité quote USDT ; ratio Q/N invariante en classification à échelle constante. L'étude ne démontre pas la latence de réception historique, ni un CUT apparié. Pas de retune ni promotion.

Rejouer : `python run.py dossier_bitstamp_H1 dossier_binance_aout_septembre dossier_binance_novembre_decembre > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont contrastes vs VOLUME, SHA256 `5ae18178e1fe4e22e5471a9808b5f917099d742222c28d9112e481e96a7045d4`. Aucun prix brut, poids ou résultat individuel publié.
