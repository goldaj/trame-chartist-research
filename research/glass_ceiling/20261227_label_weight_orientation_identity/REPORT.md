# Pourquoi une pondération TRAIN peut inverser un signe

Protocole avant calcul 2ebdcc2247b15a621d914402d3438bdf6e8d5c86. Pour une classe y, n_s,n_l sont les effectifs petites/grandes amplitudes et a_s,a_l comptent X=1. Rappel : l'amplitude du label TRAIN est connue après sa clôture ; elle ne doit pas servir de condition observable au moment de la prévision.

Après normalisation à masse N_y=n_s+n_l et prior (2,2), F_y(r) = [N_y(a_s+r a_l)+2(n_s+r n_l)]/[(N_y+4)(n_s+r n_l)]. Tous dénominateurs sont positifs si N_y>0 et r>0. Avec B_y=N_y a_s+2 n_s, C_y=N_y a_l+2 n_l, le signe de F_1−F_0 est celui de (N_0+4)(B_1+r C_1)(n_{s0}+r n_{l0})−(N_1+4)(B_0+r C_0)(n_{s1}+r n_{l1}). C'est un polynôme d'ordre au plus deux en r. L'effet entre deux poids résulte exactement de la différence des variations de F dans chaque classe, et non du nombre brut de lignes.

65025 tables entières non vides, 325125 vérifications exactes ; 9138 inversions r1→4, 60 exemples Simpson non lissés à signes intra-strates concordants. Ces comptages sur fixtures uniformément énumérées ne sont pas probabilités empiriques de marché. Exemple synthétique : classes [0,1,3,1] et [1,2,1,0] dans l'ordre (petit X0, petit X1, grand X0, grand X1), deux contrastes négatifs, contraste agrégé positif.

## Diagnostic des anciennes cohortes TRAIN (aucun score test relu)

| TRAIN | N | Δ F1−F0 uniforme | Δ grands, r4 | contraste non lissé petit | grand |
|---|---:|---:|---:|---:|---:|
| 2012–2014 | 1087 | 2,912 pp | 5,015 pp | -1 | 1 |
| 2012–2015 | 1452 | -0,769 pp | 2,188 pp | -1 | 1 |
| 2012–2016 | 1818 | -1,702 pp | 0,942 pp | -1 | 1 |
| 2012–2017 | 2183 | -0,144 pp | 2,988 pp | -1 | 1 |
| 2012–2018 | 2548 | -1,586 pp | 1,833 pp | -1 | 1 |
| 2012–2019 | 2913 | -1,612 pp | 1,543 pp | -1 | 1 |
| 2018–2018 | 365 | -11,021 pp | -9,034 pp | -1 | -1 |
| 2018–2019 | 730 | -6,509 pp | -3,905 pp | -1 | -1 |

Les six fenêtres expansives depuis 2012 ont un contraste de sens **opposé** selon l'amplitude du futur label TRAIN. En revanche, depuis 2018, les deux strates ont même signe négatif, borne du poids simplement insuffisante pour inverser l'orientation. Pour TRAIN 2012–19, F1−F0 passe de −1,612 à +1,543 pp : l'effet dans la classe y0 est −1,831 pp, y1 +1,323 pp. Pour 2018–19 le contraste passe de −6,509 à −3,905 pp, sans inversion. Cette différence est une explication algébrique du comportement observé, pas une preuve de cause économique ni une méthode pour prédire l'amplitude du **prochain** label. Tester un indicateur ex ante de l'amplitude dans un nouveau protocole serait une question différente, sans seuil ajusté à ces observations.

Deux replays identiques, aucun nouveau fit ni consultation du test au-delà des données déjà TRAIN historiques, aucune réserve. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
