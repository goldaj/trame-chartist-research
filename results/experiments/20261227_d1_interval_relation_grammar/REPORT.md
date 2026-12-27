# J+1 · Relations qualitatives entre intervalles et fermeture triangulaire
27 décembre 2026. **Résultat négatif sur la nouvelle grammaire ; témoin simple à 57,36 % exploratoire**, pas de promotion. [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/0fa0440d2953864db937625f57cb4252b6765cf3/results/experiments/20261227_d1_interval_relation_grammar/PROTOCOL.md), [runner](run.mjs), [agrégats](metrics.json).

Source identique aux autres pilotes D1 du jour, blob a8f2da91cb00fce75117ba5bf000384f240abd56, fichier tronqué à 3654 lignes, empreinte FNV-1a 64 8bc16902c74ab2e0. TRAIN 2917, MONITOR 731 (2020–21), 333 non-hausses et 398 hausses. Les 225 paires d'intervalles entiers (dont ponctuels) passent partition, inversion, miroir et transformation monotone affine ; invariance à une modification de la bougie future PASS. Deux sorties identiques (V8 hébergé), wrapper Node non exécuté séparément. 13 relations inspirées d'[Allen 1983](https://cse.unl.edu/~choueiry/Documents/Allen-CACM1983.pdf) plus P ; pas de reconstitution de chemin intrabar.

| Bras | BA % | 2020 % | 2021 % | Δ BASE pts | Borne basse pts | Réparations | Dégradations | Replis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BASE | 57.362 | 59.651 | 55.642 | 0.000 | 0.000 | 0 | 0 | 0 |
| LETTER | 49.578 | 51.195 | 48.217 | -7.784 | -11.977 | 169 | 205 | 1 |
| PAIR | 51.706 | 50.536 | 52.358 | -5.656 | -10.396 | 146 | 192 | 23 |
| BAG | 51.813 | 53.130 | 50.092 | -5.549 | -10.045 | 106 | 149 | 8 |
| TRIANGLE | 47.523 | 45.099 | 49.344 | -9.839 | -13.973 | 181 | 248 | 155 |
| LAG | 49.965 | 50.916 | 48.642 | -7.397 | -11.787 | 146 | 200 | 251 |

**Ambiguïté empirique** : à même paire de relations proches, plusieurs relations directes sont observées dans 29/64 paires sur TRAIN et 14/18 sur MONITOR, concernant 709/731 origines de MONITOR (calcul descriptif après coup). Le triangle préserve donc une distinction, mais ne la transforme pas en prévisibilité. TRIANGLE perd 4,183 points contre PAIR, LAG -1,741. BAG légèrement devant PAIR, ce n'est pas une victoire établie. Témoin simple deux signes 57,362 %, supérieur numériquement à 56,317 % TWIN historique, mais **pas de vecteur TWIN apparié, identité de cohorte non démontrée et MONITOR maintes fois exploré**. Ne pas promouvoir ni revendiquer une amélioration confirmée. Garder ce témoin simple dans les prochaines comparaisons locales, sans optimiser sur 2020/21.

Reproduction : `node run.mjs pre2022.csv` (source tronquée aux lignes 1–3654 LF final). Aucun accès réserve, aucun cours brut ni prévision par cas publié. Ne pas retuner les six bras.
