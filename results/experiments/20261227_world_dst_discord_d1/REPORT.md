# J+1 · Désaccord des horloges civiles New York–Londres
27 décembre 2026. **Résultat négatif** sur 731 jours BTC 2020/21, aucun 60 % confirmé. [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a5a5dff1d171052a9ccbf2d813fa79076ef7cdfd/results/experiments/20261227_world_dst_discord_d1/PROTOCOL.md) ; [runner](run.mjs) ; [agrégats](metrics.json).

Même CSV borné pré-2022 (blob a8f2da91cb00fce75117ba5bf000384f240abd56, empreinte FNV-1a 64 8bc16902c74ab2e0), 2914 TRAIN, 731 MONITOR, 333 non-hausses et 398 hausses. Horloge exogène connue, pas disponibilité de prix externe : [NIST](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst) et [Summer Time Order 2002](https://www.legislation.gov.uk/uksi/2002/262/pdfs/uksi_20020262_en.pdf). Six dates sentinelles et invariance futur : PASS. 49 jours discordants dans le MONITOR (28 en 2020,21 en 2021). Deux exécutions identiques V8 ; wrapper Node non exécuté séparément.

| Bras | BA totale % | 2020 % | 2021 % | Discord (49 jours) % | Δ BASE pts | Borne basse pts | Réparations | Dégradations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BASE | 52.241 | 51.259 | 53.350 | 52.833 | 0.000 | 0.000 | 0 | 0 |
| TRUE | 50.896 | 51.470 | 50.488 | 48.833 | -1.345 | -3.267 | 31 | 46 |
| SHIFT14 | 49.628 | 50.441 | 48.743 | 47.250 | -2.613 | -4.436 | 42 | 71 |
| SYNC | 50.896 | 50.349 | 51.584 | 48.833 | -1.345 | -2.640 | 22 | 37 |

L'état réel des deux horloges fait 50,896 % contre 52,241 % BASE. Il bat le décalage 14 jours mais ne bat pas le témoin unifié US, et perd précisément sur le sous-lot discordant (48,833 % contre 52,833 % BASE). 14 replis, 31 réparations et 46 dégradations ; ne pas retuner. À noter : calendrier DST, pas mesure de volumes, horaires effectifs de marchés ou mécanisme causal établi ; 49 jours regroupés en quelques épisodes, non indépendants. TWIN 56,317 % historique, comparaison descriptive seulement. Aucun ordre ni accès 2022–26.

Reproduction : `node run.mjs pre2022.csv` (CSV extrait exclusivement jusqu'à la ligne 3654, LF final). Aucun cours, prédiction individuelle ou poids publié.
