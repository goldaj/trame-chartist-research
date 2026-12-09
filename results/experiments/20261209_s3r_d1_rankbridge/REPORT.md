# D1-787 · RANKBRIDGE

**Attestation trop rare pour entraîner un modèle.** Les échanges de permutations prix–volume existent séparément en M1 et en M5. Mais demander à M5 d’attendre un échange fin **de même type**, observé dans les 15 dernières minutes, ne ferme que **4 jours sur 1 826 (0,22 %)**, et aucun jour dans TRAIN 2013–16. Les deux réalités ne sont pas interchangeables : 90 jours réunissent au moins un échange fin de type quelconque et 737 jours un échange M5 seul.

| Règle | TRAIN 2015–16 | TRAIN 2013–16 | MONITOR 2017–21 |
|---|---:|---:|---:|
| Même signature, intervalle causal | 0 | 0 | 4 |
| N’importe quel type | 9 | 18 | 90 |
| Même signature 15–30 minutes avant | 0 | 1 | 8 |
| Motif M5 seul | 253 | 474 | 737 |

Les trois variantes d’attestation restent sous le seuil préfixé de 40 exemples TRAIN : prédictions inchangées de TWIN à **54,521 %**, pas un score attribuable aux certificats. Le témoin M5 isolé atteint 53,529 % avec ses champs de ce protocole, pas exactement le même décodeur que D1-786. La couverture 4/1 826 est un résultat de segmentation et ne justifie pas de relâcher la règle sur ces mêmes labels. **Pas d’ajout au registre des grammaires testées en prévision.**

[Protocole](PROTOCOL.md) prépublié (`d3c63a2288e5befc11165db7b6066be3f987a1ed`), [code et fixtures](../../../research/token_grammar/rankbridge_d1_787.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`b304f409ed5830b08666fb028a993ef1afc608d84893de3059d825b21e7cd095`) et des sorties privées (`2a57043392625f2ecef0ba1050d3eccf512aebbb5dd64c3f8c855ba1391cba61`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.rankbridge_d1_787 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
