# WORLD · ETH/USD et ETH/BTC ne donnent pas les mêmes cibles

Paires [Bitstamp](https://www.bitstamp.net/api/) natives, mêmes fenêtres UTC, 1 460 clôtures communes, apprentissage long 718 cas (2018–19), court 365 (2019). En 2020, **276/366** directions concordent (75,4 %) ; en 2021 **267/365** (73,2 %). Le temps est apparié, la cible n’est pas identique.

| Train / lot | ETH/BTC rendements → boucle stricte | ETH/USD rendements → boucle stricte |
|---|---:|---:|
| Long / 2020 | 52,134 → 51,690 % | 54,337 → 57,151 % |
| Long / 2021 | 52,190 → 50,281 % | 55,227 → 54,481 % |
| Court / 2020 | 52,215 → 51,740 % | 52,474 → 54,953 % |
| Court / 2021 | 50,310 → 49,992 % | 56,327 → 54,529 % |

Le meilleur point du bras strict (ETH/USD 2020, +2,814 points, 28 réparations/18 dégradations) présente un IC hebdomadaire [−1,390 ; +7,027] ; la hausse ne se répète pas en 2021. Aucun des quatre contrastes hebdomadaires de *différence de gains* entre paires n’exclut zéro. Tentative distincte à surveiller : boucle **libre**, train long, ETH/USD 2021, **56,527 % contre 55,227 %**, 5 corrections/0 dégât, IC descriptif [ +0,260 ; +2,460 ] points, Brier quasi inchangé (0,252134 vs 0,252191). Ce contraste parmi plusieurs n’est pas confirmé : aucun changement avec le train court et aucune réplication sur le lot 2020. Auditer le placement de ces cinq changements sans en refaire un réglage.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py répertoire-ETHBTC répertoire-ETHUSD`. Empreintes et métriques agrégées seules publiées ; réserve 2022–26 fermée.
