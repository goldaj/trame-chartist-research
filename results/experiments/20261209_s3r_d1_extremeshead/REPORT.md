# D1-708 EXTREMESHEAD · Apprendre le chemin en plus de la direction

**54,622 % de précision équilibrée**, soit **+0,102 point** par rapport à TWIN (54,521 %), avec 54 corrections et 52 dégradations. Cela ne confirme pas une amélioration : IC95 % par mois **−1,162 à +1,305 point**. L'ordre des extrema correctement aligné est meilleur en brut que l'auxiliaire décalé et le même modèle binaire ; le Brier suit cette tendance.

| Variante | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Apprentissage direction × ordre des extrema | 54,622 % | 0,247605 | 54 / 52 |
| Apprentissage direction seule | 54,232 % | 0,247680 | 46 / 53 |
| Ordre décalé de 17 observations TRAIN | 54,105 % | 0,247713 | 30 / 38 |

L'auxiliaire change 55 décisions par rapport au binaire (+0,390 point, IC95 % −0,461 à +1,159), et 60 par rapport au décalage (+0,517 point, −0,343 à +1,368). Le maximum horaire survient d'abord dans 47,86 % des cas, le minimum dans 51,04 %, les deux dans la même heure dans 1,10 % ; dans cette dernière situation on **n'invente pas** leur ordre. Le softmax donne six probabilités à partir du jour écoulé ; on somme celles des trois chemins haussiers. Le chemin du lendemain sert uniquement de label auxiliaire pour des jours connus dans TRAIN, jamais de sélecteur au moment de la prévision. L'ordre leurre est décalé intégralement dans TRAIN sans changer le sens de clôture.

Fenêtres Bitstamp 2017–21 : 1 826 jours vérifiés, 1 706 ajustés et 120 gardent TWIN. Même seuil, embargo de vingt jours, contrôle de cohérence du label de clôture, tests synthétiques sur l'ordre et l'indétermination et invariance d'un préfixe lorsque son futur change. La méthode peut être comparée à d'autres tâches auxiliaires avec preuve indépendante ; pas de promotion de la variante sur ce score, réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/extremeshead_d1_708.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/extremeshead_d1_708.py daily708/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ni résultat par jour publié.
