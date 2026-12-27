# J+1 · Transport de trois grammaires figées : résultats

[Protocole avant calcul](PROTOCOL.md), cinq années historiques 2015–19 distinctes, incluses dans TRAIN des pilotes initiaux ; ces résultats rétrospectifs ne sont pas un test intact. Entraînement croissant avant chaque année, 20 ajustements. Fixtures PASS, deux exécutions identiques, aucune donnée de cible après 2019 utilisée, aucune réserve 2022–26.

| Année | TRAIN | Test | LAST BA | AGE BA (borne Δ) | AREA BA (borne Δ) | CLOSED BA (borne Δ) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1079 | 365 | 44.059 % | 52.153 % (4.447 pp) | 54.864 % (4.462 pp) | 53.115 % (3.760 pp) |
| 2016 | 1444 | 366 | 53.068 % | 46.136 % (-12.577 pp) | 51.364 % (-8.152 pp) | 51.502 % (-6.052 pp) |
| 2017 | 1810 | 365 | 46.597 % | 48.997 % (-2.606 pp) | 49.581 % (-2.839 pp) | 49.394 % (-2.240 pp) |
| 2018 | 2175 | 365 | 50.000 % | 50.867 % (-2.911 pp) | 51.125 % (-2.139 pp) | 51.805 % (-1.638 pp) |
| 2019 | 2540 | 365 | 51.005 % | 56.111 % (-0.653 pp) | 52.034 % (-3.002 pp) | 52.518 % (-6.051 pp) |

**Conclusion** : les trois familles battent LAST descriptivement dans 4 années sur 5 (2015, 2017, 2018, 2019), mais seulement 2015 avec borne positive pour chacune. LAST 44,059 % en 2015 est un témoin particulièrement faible ; meilleur AREA 54,864 %, donc pas une percée. En 2016 toutes perdent. AGE 56,111 % en 2019, borne −0,653 pp vs LAST. Les mêmes trois familles ont perdu face au LAST 57,362 % en MONITOR 2020/21. Cela suggère une dépendance aux régimes et que le signe seul n'est pas universel, mais ne permet pas de choisir le routeur en temps réel à partir de ces résultats. Aucun choix de règle, aucune promotion, aucun TWIN apparié. Ne pas retuner les familles sur ces dates.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont réparations/dégradations par année. Aucun prix brut, poids ou résultat individuel publié.
