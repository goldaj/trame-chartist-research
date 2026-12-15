# D1 · Le volume aligné sur la direction horaire ne corrige pas TWIN

Sur 1 826 jours BTC Bitstamp, le témoin OHLC, la somme des déplacements absolus, la part des heures positives et la concentration du volume (part du volume dans les six bougies les plus actives, soit un quart des heures) sont comparés à trois interactions volume-corps. La rotation de douze heures garde le même histogramme des volumes et change leur alignement. Il s’agit du volume échangé de la bougie, pas d’un signe de flux acheteur observé.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| OHLC | 54,410 % | 0 / 2 |
| Marges non ordonnées | 54,495 % | 11 / 12 |
| Interactions alignées | 54,215 % | 8 / 14 |
| Volumes tournés | 54,436 % | 11 / 13 |

Le vrai alignement perd **0,305 point** contre TWIN (IC95 mensuel [−0,865 ; +0,185] points), et ne dépasse pas le témoin tourné. Son Brier **0,247750** est légèrement pire que **0,247736** pour TWIN. La fixture fait varier la répartition des volumes sans changer l’enveloppe ; invariance d’échelle, contrôle UTC et mutation future réussis. 1 706 jours ajustables, aucun résultat par jour diffusé, réserve fermée. Rejouer depuis le corpus pré-2022 avec `PYTHONPATH=. python check.py chemin/d1_extrema_timestamps/check.py` en environnement CPU mono-thread.
