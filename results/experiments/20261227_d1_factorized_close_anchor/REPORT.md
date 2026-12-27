# J+1 · Factorisation clôture/ancre/désaccord

[Protocole avant calcul](PROTOCOL.md). 2919 TRAIN 2012–19, 731 MONITOR 2020/21, six bras prédiction clôture. Fixtures PASS, deux exécutions identiques, aucune réserve. JOINT/DIRECT probabilités identiques pour chaque origine, contrôle algébrique vérifié.

| Bras | BA clôture | Brier | Δ LAST pp | Borne 5% pp | Δ DIRECT pp | Borne 5% pp |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 0.24696 | 0.000 | 0.000 | 9.717 | 6.143 |
| DIRECT | 47.645 % | 0.24761 | -9.717 | -13.670 | 0.000 | 0.000 |
| JOINT | 47.645 % | 0.24761 | -9.717 | -13.670 | 0.000 | 0.000 |
| FACTOR | 42.638 % | 0.26593 | -14.724 | -21.027 | -5.007 | -9.750 |
| SPLIT | 45.712 % | 0.26921 | -11.650 | -17.636 | -1.933 | -5.461 |
| BLEND | 46.110 % | 0.25625 | -11.251 | -16.381 | -1.535 | -3.949 |

| Composante auxiliaire | BA sur sa propre cible | Brier |
|---|---:|---:|
| aS | 65.782 % | 0.21559 |
| dS | 58.061 % | 0.20333 |
| aSplit | 65.420 % | 0.21672 |
| dSplit | 51.296 % | 0.20630 |

**Conclusion** : la prédiction de déplacement de l'ancre (cible auxiliaire explicitement apprise) atteint 65,782 % avec S, mais le désaccord A/C est moins prévisible (58,061 %) et la recomposition sous indépendance conditionnelle échoue : FACTOR 42,638 %, SPLIT 45,712 %. L'écart absolu moyen JOINT–FACTOR de 7,700 points de probabilité illustre l'importance de la dépendance entre composantes ; le score DIRECT 47,645 % reste sous LAST 57,362 %. Décomposer ne crée donc pas mécaniquement une meilleure grammaire de clôture. L'ancre n'est pas un prix tradable et les scores auxiliaires ne sont pas l'objectif TRAME, pas de borne d'objectif ni validation intacte. Tester transport des composantes sur autres fenêtres distinctes, sans retuner ici. Aucun TWIN apparié, aucune promotion.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont scores par année. Aucun prix brut, poids ou résultat individuel publié.
