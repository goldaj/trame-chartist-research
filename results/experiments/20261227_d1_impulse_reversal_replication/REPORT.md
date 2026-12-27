# Réplication D1 — compensation après impulsion active
27 décembre 2026. **Résultat négatif exploratoire répliqué**, non confirmation indépendante sur nouvelle cohorte. [Protocole de réplication](https://github.com/goldaj/trame-chartist-research/blob/33c0c304dc3d9efcf1e276c40c75436899906c22/results/experiments/20261227_d1_impulse_reversal_replication/PROTOCOL.md) fixé après connaissance du premier pilote ; [runner](run.mjs) ; [agrégats](metrics.json).

Deux exécutions identiques dans le runtime hébergé JavaScript du Dot, après correction du filtre de volume pour ne lire que les observations jusqu'à t. Toutes les valeurs de BA, nombres de réparations/dommages et intervalles reproduisent le premier essai ; aucun changement de cohorte. Le wrapper Node fourni ne fut pas exécuté séparément. 3653 lignes de données 2012–21 (3654 avec en-tête), blob épinglé a8f2da91cb00fce75117ba5bf000384f240abd56, entrée du pilote précédent empreinte FNV-1a 64 8bc16902c74ab2e0. Exclusions communes : 38 origines de chauffe, dernière sans cible, 25 cibles plates, 39 historiques volume nul. 2454 TRAIN, 365 DEV, 731 MONITOR. 333 non-hausses et 398 hausses en MONITOR. Fixtures : PASS, notamment variation prix/volume futur invariant. Aucun accès réserve.

| Bras | BA 2019 | BA 2020/21 | 2020 | 2021 |
|---|---:|---:|---:|---:|
| BASE | 51.702 | 50.621 | 49.911 | 50.814 |
| COMPTES | 52.216 | 51.034 | 49.501 | 51.789 |
| APRÈS | 52.033 | 50.783 | 49.029 | 51.789 |
| AVANT | 53.014 | 51.111 | 49.706 | 51.530 |

| APRÈS contre | Différence BA (points) | Réparations | Dégradations | Intervalle descriptif 5–95% (points) |
|---|---:|---:|---:|---:|
| COMPTES | -0.251 | 16 | 18 | [-1.386 ; 0.857] |
| AVANT | -0.328 | 29 | 32 | [-1.913 ; 1.182] |

Le jeton de compensation après une forte variation à volume élevé n'améliore ni les comptes seuls ni le témoin temporel AVANT. La référence TWIN (56,317 %, 731 jours) reste descriptive : vecteur exact absent, pas de comparaison appariée avec TWIN. Aucun 60 % confirmé, aucun nouveau modèle promu. Ne pas retuner ce jeton sur le même support. Le contraste de temporalité est distinct du test d'alphabet conditionnel publié le même jour. Aucun ordre exécuté.

Reproduction : `node run.mjs pre2022.csv` avec source tronquée aux lignes 1–3654 **avant** remise au runner, LF final. Contrôle du cutoff intégré. Pas de publication des lignes de prix, prédictions individuelles ou poids.
