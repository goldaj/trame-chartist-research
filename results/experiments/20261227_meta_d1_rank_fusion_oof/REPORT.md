# Fusion de rangs : les vraisemblances n'ajoutent pas un classement exploitable

[Protocole avant fit](PROTOCOL.md) · [Code](runner.js) · [Métriques](metrics.json). Six experts exactement repris du [lot précédent](../20261227_d1_class_conditional_markov_grammar/REPORT.md), cinq folds OOF 2015–19 avec TRAIN croissant (1826 origines), MONITOR 731 jours 2020/21. Deux exécutions identiques, fixtures de mi-rang, transformation monotone, suffixe et énumération de seuil/AUC réussies. Les 6 scores experts reproduisent exactement le lot précédent. Les valeurs sont des agrégats exploratoires, aucun seuil ou score par cas publié.

| Bras | BA OOF | BA MONITOR | Borne delta LAST (pp) | AUROC MONITOR | Plafond seuil oracle (non prédictif) | Changements | Réparées / dégradées |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 49,750 | 57,362 | 0,000 | 57,362 | 57,362 | 0 | 0 / 0 |
| WORD | 52,498 | 49,355 | -12,021 | 49,237 | 52,109 | 365 | 156 / 209 |
| BAG | 52,857 | 50,398 | -11,487 | 48,539 | 50,398 | 385 | 160 / 225 |
| POSITION | 51,728 | 52,003 | -9,199 | 51,167 | 52,321 | 305 | 134 / 171 |
| MARKOV | 52,258 | 48,286 | -14,159 | 47,392 | 50,199 | 484 | 209 / 275 |
| MARKOV-REVERSE | 52,079 | 53,400 | -7,439 | 52,422 | 53,501 | 271 | 121 / 150 |
| HARD | 52,228 | 54,420 | -5,807 | 54,420 | 54,420 | 212 | 94 / 118 |
| RAW | 51,330 | 49,965 | -10,735 | 49,993 | 53,757 | 318 | 132 / 186 |
| RAW-OOF | 53,444 | 47,720 | -13,514 | 49,993 | 53,757 | 357 | 133 / 224 |
| RANK | 51,515 | 49,306 | -12,172 | 51,883 | 53,598 | 333 | 136 / 197 |
| RANK-OOF | 54,010 | 49,537 | -11,125 | 51,883 | 53,598 | 338 | 132 / 206 |
| MEDIAN-OOF | 54,115 | 49,365 | -11,545 | 51,929 | 52,940 | 344 | 135 / 209 |

BA et AUROC exprimées en %. Le score oracle n'est pas une prédiction ; il est le maximum sur les seuils réalisables à classement fixe, calculé après connaissance des réponses, sans appliquer ce seuil. Pour les règles OOF, seules les réponses OOF ont fixé la coupure de la décision MONITOR.

**Résultat discriminant :** RANK-OOF améliore RAW-OOF de 1,817 pp en point sur MONITOR (49,537 % vs 47,720 %) et le classement par rang a AUROC 51,883 % contre 49,993 % pour RAW. Cela ne traduit pas un avantage par rapport au témoin à un signe, 57,362 %. Même avec une sélection parfaite a posteriori d'un seuil unique, le rang moyen plafonne à 53,598 %, le score brut à 53,757 %, la médiane des rangs à 52,940 %. Le meilleur ensemble causal est HARD 54,420 %, encore sous LAST. Toutes les bornes par rapport à LAST sont négatives. La meilleure BA OOF MEDIAN-OOF (54,115 %) retombe à 49,365 %. **Le problème n'est pas la seule coupure, ni l'échelle de score : les classements fusionnés eux-mêmes restent faibles sur ces dates.**

Cela ne borne pas un nouveau classement conditionnel ou l'ajout d'une information réellement distincte. Ne pas optimiser les poids de la moyenne ou retenir un seuil oracle de ce lot. TWIN 56,317 % historique non apparié. 12 bras/replays de décision (incluant les six témoins reproduits, cinq folds OOF sous-jacents ; pas douze grammaires uniques). Aucun 60 % confirmé, réserve 2022–26 intacte.
