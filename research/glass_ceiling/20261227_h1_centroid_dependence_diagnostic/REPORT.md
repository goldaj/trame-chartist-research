# Dépendance H+1 des décisions observées : diagnostic de sensibilité

8 rejeux à parité exacte métriques/support du lot centroïde H+1, 8738 TRAIN / 2884 TEST (1442×2), 16 SHA, aucune nouvelle archive, réserve fermée. Trois décisions examinées selon protocole (LAST/W-CROSS/E-CROSS), six estimations HAC absolues et six appariées, trois longueurs bootstrap. Ce sont des diagnostics, pas de nouveau modèle ni sélection.

| Bras | HAC lag | SE iid BA (pp) | SE HAC BA (pp) | ratio variance | n_eff descriptif |
|---|---:|---:|---:|---:|---:|
| LAST | 24 | 0.924 | 0.900 | 0.948 | 3042 |
| LAST | 168 | 0.924 | 0.885 | 0.916 | 3147 |
| W-CROSS | 24 | 0.924 | 0.897 | 0.942 | 3062 |
| W-CROSS | 168 | 0.924 | 0.872 | 0.891 | 3236 |
| E-CROSS | 24 | 0.924 | 0.900 | 0.948 | 3042 |
| E-CROSS | 168 | 0.924 | 0.894 | 0.936 | 3082 |

| Bras | Blocs (h) | Borne BA absolue | Borne gain vs LAST (pp) |
|---|---:|---:|---:|
| LAST | 1 | 54.465 % | 0.000 |
| LAST | 24 | 54.514 % | 0.000 |
| LAST | 168 | 54.707 % | 0.000 |
| W-CROSS | 1 | 54.529 % | 0.000 |
| W-CROSS | 24 | 54.569 % | 0.000 |
| W-CROSS | 168 | 54.797 % | 0.000 |
| E-CROSS | 1 | 54.377 % | -0.138 |
| E-CROSS | 24 | 54.436 % | -0.138 |
| E-CROSS | 168 | 54.628 % | -0.168 |

LAST : SE iid 0,924 pp, HAC24 0,900 et HAC168 0,885 pp ; variances relatives 0,948 et 0,916. Le n_eff descriptif est même supérieur à n par corrélations estimées négatives, **pas preuve que les heures sont indépendantes ni que le vrai échantillon compte davantage d'observations**. Contrairement au scénario extrême synthétique, ce témoin n'affiche pas d'inflation de variance détectée par ces estimateurs sur ce lot.

Pour W-CROSS, le gain ne repose que sur deux corrections ; l'influence du delta est très clairsemée, donc le n_eff calculé est fragile (ratio HAC168 0,891), sans interprétation en nombre réel de changements. Les trois bootstraps donnent borne appariée exactement 0 et borne absolue entre 54,529 et 54,797 %, loin de 60 %. E-CROSS perd deux décisions et son ratio HAC168 du delta est 1,188, borne appariée −0,168 pp ; le comportement de la différence n'est pas forcément le même que celui des performances absolues. C'est pour cette raison qu'il faut mesurer les différences appariées et les événements activés, pas uniquement la dépendance des signes ni des bougies. Pas d'ajustement à posteriori, pas de preuve de couverture sur nouvelle période. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
