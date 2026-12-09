# H1-878 · RELAYUSD

Bitstamp et Coinbase se relaient en **amplitude**, alors que leurs rendements gardent tous deux le même signe. Une coupe est obtenue dans **1 015 des 1 256 heures appariées (80,8 %)**. Le modèle change 59 décisions et donne **54,679 % contre 55,664 % pour CUT** sur ces heures, soit −0,985 point (IC blocs mois [−2,026 ; +0,030]). Il ne fait pas mieux en changeant seulement la place du prix de départ à l’évaluation.

| Label, sans modifier les décisions | CUT | Relais | Écart |
|---|---:|---:|---:|
| Bitstamp natif | 55,664 % | 54,679 % | −0,985 point |
| Départ Bitstamp, arrivée commune | 55,186 % | 54,361 % | −0,825 point |
| Départ Coinbase, même arrivée | 54,860 % | 53,850 % | −1,010 point |
| Cohorte historique totale, cible officielle | 55,714 % | 55,686 % | −0,029 point |

Le témoin à jambe Coinbase retardée donne 55,640 % sur les mêmes heures avec label natif ; le simple changement de classement 54,968 %, le relais avec signe renversé 54,925 %. Aucun score cible n’est redéfini. Le dernier point en entrée est déjà deux heures avant l’origine ; il ne partage pas directement le prix de départ du label. La passation décrit deux variations horaires, pas l’initiative d’un marché. Le TRAIN total compte 1 861 heures, dont 1 343 fermetures.

[Protocole](PROTOCOL.md) prépublié (`cbbbc634c779c4cc8c8d73bd299d7d2c91212b4e`), [code et fixtures](../../../research/token_grammar/relayusd_h1_878.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`eb7047ce9db29ed82d236b1160fb246170d89f77a5c4427c302bd7744da8b4c5`) et des sorties privées (`ac1b28f5407e67f56c1f6b1e3363a730e72c8622a9c15f85b9306c9a0395b411`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.relayusd_h1_878 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
