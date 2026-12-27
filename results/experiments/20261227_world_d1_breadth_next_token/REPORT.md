# Prochain token de largeur du monde (quatre actifs)

[Protocole](PROTOCOL.md) gelé au commit 67c845e24530ad11ca927a701241daf4b1cd0284. 14 ajustements de cibles auxiliaires, fixtures PASS et 16 SHA, aucune réserve. **Cible différente de direction BTC.** K=compte 0–4 actifs en hausse, groupe DOWN/TIE/UP. BA = moyenne des rappels par classe.

| Fenêtre | Modèle | K exact | K BA | Groupe exact | Groupe BA | NLL K |
|---|---|---:|---:|---:|---:|---:|
| 2019–2019 | MARGINAL | 32.329 % | 20.000 % | 45.205 % | 33.333 % | 1.51425 |
| 2019–2019 | CURRENT-K | 35.616 % | 22.526 % | 47.945 % | 36.251 % | 1.51537 |
| 2019–2019 | IDENTITY | 35.616 % | 23.709 % | 48.219 % | 36.406 % | 1.55094 |
| 2019–2019 | K-TRANS | 33.151 % | 21.361 % | 47.397 % | 35.497 % | 1.58663 |
| 2019–2019 | CHURN | 32.329 % | 20.841 % | 46.575 % | 34.891 % | 1.55119 |
| 2019–2019 | LAG-K | 32.055 % | 19.980 % | 45.753 % | 33.970 % | 1.51817 |
| 2019–2019 | INDEP | 11.233 % | 18.259 % | 29.589 % | 34.596 % | 2.19695 |
| 2020–2021 | MARGINAL | 29.412 % | 20.000 % | 40.903 % | 33.333 % | 1.47881 |
| 2020–2021 | CURRENT-K | 36.936 % | 22.797 % | 52.394 % | 38.858 % | 1.48268 |
| 2020–2021 | IDENTITY | 35.841 % | 22.582 % | 51.163 % | 38.362 % | 1.50874 |
| 2020–2021 | K-TRANS | 36.799 % | 22.867 % | 48.837 % | 37.463 % | 1.51389 |
| 2020–2021 | CHURN | 36.525 % | 22.573 % | 48.290 % | 36.890 % | 1.51583 |
| 2020–2021 | LAG-K | 28.591 % | 19.043 % | 42.408 % | 33.056 % | 1.49045 |
| 2020–2021 | INDEP | 10.260 % | 20.000 % | 28.454 % | 33.843 % | 2.25699 |

2020/21 CURRENT-K exact36,936 % contre marginal29,412 % (+7,524 pp, borne descriptive+5,335), groupe52,394 vs40,903 (+11,491 pp, borne+8,208), mais BA groupe38,858 %. NLL K 1,48268 vs marginal1,47881 (pire). IDENTITY/K-TRANS/CHURN n'améliorent pas CURRENT-K en exactitude. INDEP a 10,260 % de K exact car les actifs ne sont pas indépendants dans cette représentation ; ce résultat illustre que la distribution jointe doit respecter leur synchronie, pas un test causal d'indépendance économique. 2019 CURRENT-K +3,288 pp vs marginal, borne négative, pas transport confirmé. [Agrégats](metrics.json), [code](run.py), pas d'équivalence à l'objectif 60 %, aucune promotion ni prédiction individuelle publiée.
