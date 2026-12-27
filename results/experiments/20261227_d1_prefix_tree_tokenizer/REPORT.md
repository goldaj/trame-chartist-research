# J+1 · Tokeniseur à arbre préfixe induit

[Protocole avant calcul](PROTOCOL.md). 2891 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. 3652 bits de signes. Fixtures prefix-free, Kraft=1, reconstruction intégrale et invariance causale PASS. Après premier calcul, diagnostic agrégé d'identité des arbres ajouté, aucune modification des résultats ; deux exécutions finales identiques. Aucune réserve.

| Bras | BA | Accuracy | Replis LAST | Δ LAST pp | Borne 5% pp | Δ FIX3 pp | Borne 5% pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 0 | 0.000 | 0.000 | 5.243 | 1.075 |
| FIX3 | 52.119 % | 52.668 % | 0 | -5.243 | -9.828 | 0.000 | 0.000 |
| FREQ8 | 52.119 % | 52.668 % | 0 | -5.243 | -9.828 | 0.000 | 0.000 |
| REVERSE8 | 52.119 % | 52.668 % | 0 | -5.243 | -9.828 | 0.000 | 0.000 |
| RANDOM8 | 48.325 % | 50.752 % | 3 | -9.037 | -12.404 | -3.794 | -6.726 |
| ONLINE-FREQ | 50.112 % | 50.616 % | 0 | -7.250 | -11.286 | -2.007 | -3.428 |

**Conclusion** : FREQ8 et REVERSE8 sont exactement le même arbre que FIX3 (1217 tokens et 1 bit ouvert, même décisions), pas trois grammaires distinctes. RANDOM8 1611 tokens, aucune amélioration ; ONLINE-FREQ 50,112 % contre 52,119 % figé. LAST 57,362 %. L'induction par fréquence ne découvre aucune frontière nouvelle sur ce flux de signes au budget fixé : les symboles sont suffisamment proches en fréquence pour aboutir à la structure équilibrée. Ce n'est pas une conclusion sur d'autres alphabets ou arbres. Ne pas retuner le nombre de feuilles après résultats, aucune promotion, aucun TWIN apparié. Aucun ratio bits compressé revendiqué.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont identité des arbres (booléens seulement) et résultats par année. Aucun prix brut, arbre ajusté, poids ou résultat individuel publié.
