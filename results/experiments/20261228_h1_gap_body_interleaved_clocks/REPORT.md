# Deux horloges intercalées écart/corps H+1 : le contrôle corps seul donne un gain local non transporté

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 20 évaluations, 16 archives natives SHA-256, 8 740 TRAIN et deux DEV de 1 444 heures ; 39 366 tests de mode, 157 464 contrôles préfixe et reflet, 2 012/2 259 frontières gap/corps exactement reproduites dans les contrôles croisés. Réinitialisation à chaque trou.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55,058 % | 56,932 % |
| GAP-ONLY | 55,058 % | 56,932 % |
| BODY-ONLY | 55,058 % | 56,932 % |
| ASYNC | 54,902 % | 56,881 % |
| SYNC-FIX4 | 55,058 % | 56,932 % |
| GAP-CLOCK | 54,663 % | 56,780 % |
| BODY-CLOCK | 54,959 % | 57,489 % |
| ASYNC-LAG | 54,513 % | 56,244 % |
| AGE-DIFF | 55,058 % | 56,932 % |
| FRESH | 55,058 % | 56,932 % |

247/246 émissions gap, 268/280 corps ; 37/60 simultanées. Les tokens ASYNC diffèrent du fixe sur 1 118/1 145 heures, et du contrôle BODY-CLOCK sur 741/741, mais ne changent que 21/23 décisions contre LAST (−3/−1 bonnes réponses nettes, bornes négatives). GAP-ONLY, BODY-ONLY, FIX4, AGE-DIFF et FRESH reproduisent exactement LAST dans les deux fenêtres. **BODY-CLOCK**, où les deux contenus utilisent les frontières du corps, 57,489 % en novembre–décembre vs LAST 56,932 %, +8 net, 20 bascules et borne descriptive +0,139 pp. En août–septembre, 54,959 % vs55,058 %, −2 net et borne −0,459 pp. Ce gain local ne se transfère pas ; il n'est pas attribuable à deux horloges indépendantes. SYNC-FIX4, GAP-CLOCK, BODY-CLOCK isolent le calendrier à contenu comparable ; pas de retune, aucune promotion.

Cohortes exploratoires, CUT non apparié, réserve fermée, pas de prix ou vecteur par date publié.
