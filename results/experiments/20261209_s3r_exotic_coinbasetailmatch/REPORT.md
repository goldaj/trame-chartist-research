# H1-883 · COINBASETAILMATCH

**Une première source Coinbase à cinq minutes est qualifiée : 11 jours sur 12, 239 heures communes.** Toutes les 239 dernières clôtures à cinq minutes sont exactement égales à leur clôture horaire dans **chacune** des deux places. Trois des 242 heures prévues sur les jours récupérés ont des données ou fenêtres insuffisantes ; la journée d’avril 2019 n’a pas été téléchargée (URLError, non remplacée). Aucun contenu brut redistribué.

| Départ du label, arrivée commune | Bitstamp plein | Bitstamp sans 5 min | Coinbase plein | Coinbase sans 5 min |
|---|---:|---:|---:|---:|
| Bitstamp | 52,343 % | 53,025 % | 51,880 % | 49,427 % |
| Coinbase | 51,036 % | 50,379 % | 52,355 % | 50,564 % |

Ce tableau inverse le dernier mouvement observé sur chaque place, **sans apprendre de modèle**. Sur les 239 heures, retirer les cinq dernières minutes n’a pas le même effet selon la place et le départ ; le contraste propre–croisé de cet effet vaut **−1,000 point** (IC 95 % par jours [−2,120 ; +0,028]). Les labels divergent sur **29 heures (12,1 %)**. Le petit lot ne confirme ni n’annule l’effet observé sur CUT dans H1-877 ; ici on utilise une règle d’inversion simple, pas un modèle Coinbase entraîné. Une clôture identique ne garantit ni le même instant du dernier échange ni une cotation exécutable. Les restrictions de la source viennent de [la documentation de l’API Coinbase](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles).

[Protocole](PROTOCOL.md) prépublié (`9dd40e08643df45dcc66b1b694aae547cb140036`), [code et fixtures](../../../research/token_grammar/coinbasetail_h1_883.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`8efd6b00fa4fdce75d113e41b3f188426bdf113a9a40f30b6db2824f9593779a`). Commande à partir des entrées Bitstamp et Coinbase H1 épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.coinbasetail_h1_883 CACHE SORTIE.json fetch`, puis sans `fetch`. Aucun prix brut ni prédiction individuelle publié, aucun ordre, aucun ajustement, réserve 2022–26 fermée.
