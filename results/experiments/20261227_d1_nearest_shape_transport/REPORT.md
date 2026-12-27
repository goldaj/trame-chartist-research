# J+1 · Transport de la mémoire associative des formes

[Protocole avant calcul](PROTOCOL.md). Six fenêtres 2015–19 et 2020/21, entraînement exclusivement antérieur à chacune, 36 ajustements/replays. Corpus historique réutilisé : aucun test indépendant. Fixtures PASS, deux exécutions identiques (environ 52 s cumulées), aucune réserve.

| Fenêtre | LAST BA | SHAPE BA (borne Δ vs LAST) | MAG | BAG | REVERSE | SAME |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 47.581 % (-0.987 pp) | 50.107 % | 49.857 % | 50.805 % | 51.370 % |
| 2016 | 53.068 % | 51.209 % (-6.707 pp) | 48.187 % | 49.515 % | 51.694 % | 51.832 % |
| 2017 | 46.597 % | 51.130 % (-0.966 pp) | 50.699 % | 52.388 % | 54.724 % | 51.345 % |
| 2018 | 55.632 % | 48.132 % (-12.275 pp) | 51.689 % | 49.255 % | 51.668 % | 51.948 % |
| 2019 | 51.005 % | 51.653 % (-5.440 pp) | 49.061 % | 48.628 % | 46.684 % | 50.457 % |
| 2020–21 | 57.362 % | 52.854 % (-9.223 pp) | 49.876 % | 48.663 % | 50.369 % | 52.701 % |

**Conclusion** : SHAPE bat LAST descriptivement 3/6 fenêtres (2015, 2017, 2019), aucune borne positive. En 2015, SAME/REVERSE/MAG ont bornes positives contre LAST particulièrement faible (44,059 %), sans atteindre 60 %. En 2017 les témoins BAG/REVERSE battent descriptivement SHAPE et ont borne positive contre LAST. Pas de robustesse de l'ordre des trajectoires ; sur 2020/21 SHAPE 52,854 % contre LAST 57,362 %, tous témoins inférieurs encore. Ne pas choisir k ou l'ordre sur ces fenêtres. Aucun TWIN apparié, aucune promotion.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont toutes bornes, Brier et réparations. Aucun prix brut, trajectoire, poids ou résultat individuel publié.
