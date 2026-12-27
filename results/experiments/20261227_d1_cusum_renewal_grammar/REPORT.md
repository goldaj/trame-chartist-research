# J+1 · Frontières CUSUM normalisées

[Protocole avant calcul](PROTOCOL.md). 2861 TRAIN 2012–19, 731 MONITOR 2020/21, six bras. 3622 mouvements normalisés, médianes nulles 0. FIX4 905 tokens et 2 observations ouvertes ; ABS 1200 tokens et 0 ouverte ; CUSUM 651 tokens et 27 ouvertes. Reconstruction de la séquence normalisée (elle est clippée, pas le prix brut), fixture alternance, invariance de l'échelle et du futur. Fixture de reconstruction explicite complétée après premier calcul, sans modification des résultats ; deux sorties finales identiques. Aucune réserve.

| Bras | BA | Accuracy | Replis LAST | Δ LAST pp | Borne 5% pp | Δ FIX4 pp | Borne 5% pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 0 | 0.000 | 0.000 | 6.478 | 2.027 |
| FIX4 | 50.884 % | 51.163 % | 0 | -6.478 | -11.469 | 0.000 | 0.000 |
| ABS | 49.958 % | 51.436 % | 1 | -7.404 | -12.322 | -0.926 | -5.111 |
| CUSUM | 54.632 % | 54.309 % | 3 | -2.730 | -7.030 | 3.748 | -0.577 |
| CUSUM-AGE | 52.407 % | 51.300 % | 0 | -4.955 | -9.143 | 1.523 | -2.459 |
| ONLINE-CUSUM | 55.293 % | 55.404 % | 3 | -2.069 | -6.861 | 4.409 | -0.186 |

**Conclusion** : CUSUM 54,632 %, ONLINE-CUSUM 55,293 % contre FIX4 50,884 %, ABS 49,958 %, LAST 57,362 %. Les deux frontières signées améliorent descriptivement FIX4, mais bornes négatives et aucun progrès face au témoin simple. L'actualisation après vraie réponse gagne descriptivement 0,662 pp face à CUSUM ; absence de test indépendant. Le découpage signé est substantiellement différent du fixe (651 tokens vs 905), néanmoins aucun gain confirmé. Ne pas retuner seuil de cumul ou catégories après résultats. Aucun TWIN apparié, aucune promotion.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont résultats par année. Aucun prix brut, poids ou résultat individuel publié.
