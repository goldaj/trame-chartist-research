# D1-330 TOKENBUDGET — ce qu'un token factorisé permet de récupérer

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/tokenbudget_d1.py) · [Agrégats](metrics.json) · [Guide](../../../research/token_grammar/GUIDE_BONNE_GRAMMAIRE_20261207.md)

Échantillon Bitstamp : 90 origines en janvier–mars 2017 pour construire une table de 64 tokens, 90 origines distinctes en janvier–mars 2021 pour lire les huit fragments clos. Le calendrier, le masque, l'âge et la table sont comptés dans la taille réellement sérialisée.

| Découpage | Champs seuls (bits/jour) | Table + échappement (bits/jour) | Tokens vus par table |
|---|---:|---:|---:|
| Fixe | 131,73 | 80,44 (−38,9 %) | 88,61 % |
| Adaptatif | 131,73 | 87,64 (−33,5 %) | 79,58 % |

**Même information décodée dans les deux codecs** : signe, durée et âge exacts, quatre ratios récupérables exactement à la précision quantifiée de huit niveaux. Avant quantification, les écarts absolus moyens (échelle d'origine du ratio) vont de 2,88 à 5,65 points en fixe et 3,16 à 6,31 points en adaptatif. L'erreur maximale sur efficacité signée est d'environ 0,143 sur l'intervalle [−1,1]. L'échappement assure le stockage des tokens inconnus ; attribuer un seul identifiant fermé au modèle ne produirait pas cette propriété. Les attributs restent disponibles séparément au décodage. La comparaison de codecs ne dit rien sur la valeur prédictive ni sur la possibilité de reconstruire les prix bruts.

Deux sorties identiques, round-trip y compris présence, date et âge, collisions/exceptions testées. Aucun label, aucun fit de direction, aucun accès à la réserve. Test d'ingénierie de représentation sur deux lots pré-2022 et un seul budget. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/tokenbudget_d1.py daily330/metrics.json`.
