# D1-811 · LEADPHRASE

**Quatre lettres d’avance constatées ne battent pas TWIN.** Une séquence de signes ETH/BTC est dite en avance lorsqu’elle se retrouve exactement une heure plus tard dans BTC/USD, alors que le simultané et l’avance inverse ne concordent pas sur plus de deux positions. La grammaire ne ferme qu’après observation de ces deux séquences : aucune anticipation rétrospective, aucune inférence de causalité. ETH/BTC est la paire directe Binance ; BTC/USD vient de Bitstamp.

| Variante | Jours d’émission | Jours ajustés | Précision sur les 1 826 jours, repli TWIN |
|---|---:|---:|---:|
| Avance ETH/BTC d’une heure | 244 | 190 | 54,071 % |
| Même règle, ETH/BTC retardé de 24 h | 266 | 207 | 54,317 % |
| Avance inverse | 195 | 149 | 53,817 % |
| Alignement simultané seul | 376 | 297 | 54,097 % |
| TWIN gelé | — | — | 54,521 % |

Les sources donnent 696 jours éligibles, aucune donnée ETH/BTC ajoutée avant les entrées qualifiées. La variante principale change 34 décisions, perd 0,449 point (IC95 % par mois [−1,079 ; +0,151]), Brier 0,247939 contre 0,247736. Sur ses propres 190 jours, 52,833 % contre TWIN 57,111 %. L’intersection de tous les supports ajustés est sous la barre de 40 jours : aucune inférence par comparaison des modèles sur ce petit commun. Détecter un alignement déjà passé ne garantit pas sa continuation à J+1.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/leadphrase_d1_811.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de sens d’avance, du témoin simultané et du suffixe. Pas de prédictions individuelles publiques ni ouverture de la réserve 2022–26. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/leadphrase_d1_811.py /tmp/trame-leadphrase
```
