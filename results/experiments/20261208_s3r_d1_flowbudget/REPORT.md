# D1-607 FLOWBUDGET — la pression initiatrice comme budget de découpe

[Protocole](PROTOCOL.md) gelé avant l'essai (7971f7748aa93c6794446787265b7f88fb7a73da). Une phrase se termine lorsque l’imbalance signée cumulée des achats initiateurs Binance franchit, d’un côté ou de l’autre, trois fois la médiane des imbalances absolues des 24 heures précédentes (plancher 0,025). Chaque phrase clôt son propre budget, sans reporter l’excès ; la suite ouverte porte un âge, pas une durée future. Le signe du paquet est comparé aux corps Bitstamp observés pendant sa formation. Aucun écart de prix entre devises ni arbitrage supposé. Témoins : coupure toutes les six heures, décalage d’un jour du flux avec seuil antérieur correspondant, toutes les amplitudes ramenées à la médiane préalable, et marges seulement. Les 72 H1 Binance s’achèvent à l’origine moins 2 h.

| Variante | Sur les 1 376 jours ajustables | Sur 1 826 origines | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| base | 54,376 % | 54,521 % | 0 / 0 |
| cross | 54,188 % | 54,360 % | 76 / 78 |
| fixed | 53,584 % | 53,860 % | 56 / 65 |
| lag | 53,064 % | 53,495 % | 82 / 99 |
| margins | 54,202 % | 54,410 % | 8 / 11 |
| uniform | 52,827 % | 53,275 % | 60 / 79 |

**Pas de gain.** 54,188 % contre 54,376 % pour TWIN sur support égal (−0,188 point ; IC apparié mensuel 95 % [−1,938 ; +1,526]). Les marges seules font 54,202 % et meilleur Brier sur le support que la ponctuation. Sur 1 376 fenêtres, 1 367 contiennent au moins une coupe, 1 342 signatures diffèrent du témoin à amplitude uniforme. Le meilleur écart vs ce témoin (+1,361 point) reste compatible avec zéro et ne dépasse pas TWIN. Repli hors cohorte ajustable.

Même inventaire de flux mais ordre différent : un motif de deux signes identiques ferme là où l’alternance ne ferme pas. Mutation future hors fenêtre inchangée et modification de la fenêtre courante sans effet sur son seuil déjà fixé. Source Bitstamp et 53 archives Binance vérifiées, [empreintes et métriques](metrics.json), Ridge résiduel mensuel, 20 jours d’embargo et 90 apprentissages minimum. Deux replays exacts (métriques et prédictions privées), 2,61 s à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/flowbudget_d1.py daily607/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
