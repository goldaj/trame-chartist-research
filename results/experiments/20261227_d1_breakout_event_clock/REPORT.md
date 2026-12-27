# J+1 · Horloge événementielle des ruptures : résultats

[Protocole avant calcul](PROTOCOL.md). 2905 dates TRAIN (première cible 18 janvier 2012, warmup commun), 731 dates MONITOR 2020/21. Six bras, aucun accès à la réserve. Fixtures PASS, deux exécutions identiques, FNV1a64 8bc16902c74ab2e0.

| Bras | BA | Accuracy | Cellules ≥20 | Replis | Δ LAST pp | Borne 5% | Δ FIXE pp | Borne 5% | Réparations / dégradations vs FIXE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 2 | 0 | 0.000 | 0.000 | 4.263 | 1.518 | 138 / 131 |
| FIXE | 53.098 % | 55.951 % | 4 | 0 | -4.263 | -7.267 | 0.000 | 0.000 | 0 / 0 |
| EVENT | 54.624 % | 57.319 % | 4 | 0 | -2.737 | -5.794 | 1.526 | -0.048 | 28 / 18 |
| AGE | 54.710 % | 56.772 % | 14 | 0 | -2.651 | -6.478 | 1.612 | -0.445 | 52 / 46 |
| CLOCK | 52.492 % | 54.036 % | 26 | 29 | -4.870 | -8.454 | -0.606 | -2.791 | 60 / 74 |
| LAG | 48.828 % | 49.111 % | 33 | 26 | -8.534 | -12.171 | -4.271 | -6.943 | 148 / 198 |

**Conclusion** : AGE 54,710 % dépasse descriptivement FIXE 53,098 % de 1,612 pp, mais la borne est négative. CLOCK 52,492 % fait moins bien, LAG 48,828 % aussi. LAST atteint 57,362 %, exactement le même score constaté dans le diagnostic [de transport à un/deux signes](../20261227_meta_d1_two_sign_transport/REPORT.md), sans transférabilité établie. Aucun gain du découpage événementiel face au signe simple et aucune promotion. Ne pas redistribuer les catégories d'âge à partir du MONITOR. TWIN n'est qu'un repère descriptif, sans vecteurs appariés.

Rejouer : enregistrer uniquement lignes 1–3654 LF du CSV épinglé par le protocole ; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont scores par année. FNV contrôlé avant calcul. Le test porte sur clôtures ; ne prétend pas simuler une disponibilité intrajournalière ni un rendement financier. Pas de prix brut, poids ou résultat individuel publié.
