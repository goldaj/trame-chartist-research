# D1-818 · WORLDSTATE

Le token monde de H1-904 est transféré à J+1 : trois marchés, mêmes règles locales de clôture et mêmes clauses de cofermeture, de sens et d’ordre. 275 dates identiques, avril–décembre 2021. TRAIN fixe : 413 observations à deux actifs ; 176 dates à support PAXG avant la purge de mars. Comparer les apports sur le même support d’apprentissage (colonne de droite).

| Bras | TRAIN BTC–ETH/BTC | TRAIN sur support PAXG |
|---|---:|---:|
| TWIN gelé, ces mêmes dates | 56,34 % | 56,34 % |
| BTC seul, token du pilote | 53,43 % | 53,08 % |
| Deux blocs, sans relations | 53,80 % | 54,18 % |
| Deux blocs, avec relations | 53,42 % | 54,54 % |
| Trois blocs, sans relations | — | 51,98 % |
| Trois blocs, relations simultanées | — | **57,42 %** |
| Trois blocs, relations retardées d’une semaine | — | 52,72 % |
| Ratio synthétique BTC/USD sur PAXG/USDT seul | — | 53,79 % |
| Trois blocs sans relations, plus le ratio | — | 53,79 % |

Le bras à trois marchés simultanés est **+1,08 point** contre TWIN sur ce sous-ensemble (IC95 % par mois **[−5,05 ; +6,45]**), Brier 0,24951 contre 0,25053. Le gain nominal contre les mêmes trois blocs sans relations est +5,44 points (intervalle marginal [+0,38 ; +10,57], mais borne basse corrigée −0,76 point). Neuf blocs mensuels et 275 dates : **ni gain établi contre TWIN, ni validation du seuil de 70 %**. Les ratios ne sont pas des cotations d’or spot ; une relation peut provenir en partie des cotations communes.

Sur 274 transitions, prédire le signe suivant du bloc BTC avec le tuple des trois signes coûte 1,090 bit par date, contre 1,039 avec le bloc BTC seul. Pas de progrès établi sur la prévision du token ; seul son sous-champ de signe est testé. Cette séparation explique pourquoi un score de direction nominalement meilleur ne démontre pas qu’on apprend à mieux écrire la suite des tokens.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldstate_d1_818.py) · [Métriques et empreintes](metrics.json). Deux répliques concordantes. Pas de nouveau découpage canonique comptabilisé, ni de prix brut, ni de réserve 2022–26, ni d’ordre.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldstate_d1_818.py /tmp/trame-worldstate-d1
```
