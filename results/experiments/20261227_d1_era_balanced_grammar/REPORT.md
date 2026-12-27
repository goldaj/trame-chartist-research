# J+1 · Entraînement équilibré par années

[Protocole avant calcul](PROTOCOL.md). 2890 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. Fixtures PASS ; vérification explicite de majorité stricte et des effectifs annuels après premier calcul, deux exécutions finales strictement identiques aux premières. Aucun accès réserve.

| Bras | BA | Accuracy | Replis LAST | Δ LAST pp | Borne 5% pp | Δ POOL pp | Borne 5% pp | Changements vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 0 | 0.000 | 0.000 | 2.259 | -1.439 | 0 |
| POOL | 55.103 % | 55.677 % | 0 | -2.259 | -6.200 | 0.000 | 0.000 | 259 |
| YEAR | 55.103 % | 55.677 % | 0 | -2.259 | -6.200 | 0.000 | 0.000 | 259 |
| VOTE | 56.519 % | 55.404 % | 393 | -0.842 | -3.328 | 1.416 | -0.916 | 97 |
| CONSENSUS | 56.366 % | 55.130 % | 607 | -0.996 | -3.150 | 1.263 | -1.139 | 65 |
| SHUFFLE | 51.229 % | 53.488 % | 0 | -6.132 | -10.965 | -3.874 | -6.202 | 395 |

**Conclusion** : YEAR égale POOL 55,103 %, VOTE 56,519 % et CONSENSUS 56,366 % se rapprochent de LAST 57,362 %, sans l'améliorer ; 393 et 607 replis LAST respectivement. SHUFFLE 51,229 %, une seule permutation. Restriction des décisions à des régularités inter-années ne produit pas de gain absolu : au contraire, le repli frugal explique une partie du rapprochement. Lissage par année modifie l'effet de taille mais le poids nominal est 1/8 chaque année. Pas de retune, aucune promotion, aucun TWIN apparié. Le témoin LAST a déjà échoué en transport historique.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont effectifs par année et scores annuels. Aucun prix brut, poids ou résultat individuel publié.
