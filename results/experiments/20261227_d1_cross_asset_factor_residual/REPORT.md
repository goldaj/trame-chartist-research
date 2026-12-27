# J+1 · Facteur crypto et résidu relatif BTC

[Protocole avant calcul](PROTOCOL.md). 690 TRAIN 2018–19, 731 MONITOR 2020/21, six bras. 16 fichiers natifs vérifiés, trois lignes LTC hors année retirées ; aucune date de plus exclue pour médiane nulle. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Changements | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 0.000 | 0.000 | 0 | 0 / 0 |
| FACTOR | 57.362 % | 56.908 % | 0.000 | 0.000 | 0 | 0 / 0 |
| RESID | 57.362 % | 56.908 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BOTH | 57.362 % | 56.908 % | 0.000 | 0.000 | 0 | 0 / 0 |
| DISP | 57.297 % | 57.319 % | -0.065 | -1.489 | 39 | 21 / 18 |
| LAG | 57.110 % | 57.729 % | -0.252 | -1.935 | 88 | 47 / 41 |

**Conclusion** : FACTOR, RESID et BOTH laissent le score LAST à 57,362 %. Les agrégats permettent de distinguer modification de décision et égalité de score. DISP 57,297 %, LAG 57,110 %, aucun gain. Les altcoins retardés donnent un facteur relatif causal en temps événementiel mais pas une preuve de réception effective ; ne pas interpréter ce pilote comme évaluation de tous les actifs d'Hyperliquid. Le signe simple a déjà échoué en transport historique. Ne pas retuner les catégories sur MONITOR, aucune promotion ni TWIN apparié.

Rejouer : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `e60ba0e15369fc406ca02793e07d9ecfb211f402e57ef89ad3920cae343f61e0`. Aucun prix brut, poids ou résultat individuel publié.
