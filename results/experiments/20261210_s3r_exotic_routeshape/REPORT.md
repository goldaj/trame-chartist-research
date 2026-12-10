# H1-943 · ROUTESHAPE : le routage dynamique change la coupe, pas dans le bon sens
Sur un seul flux horaire causal, les deux derniers vrais mots choisissent le prochain découpage. Les horloges de censure sont les mêmes. À la coupure de la prévision, les champs sont ceux du dernier fragment émis ; rien n'utilise la durée future d'un fragment ouvert. Les origines restent les **43 800** du banc CUT.

| Variante, TRAIN long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Choix par les deux derniers mots (principal) | 55,576 % |
| RUPTURE fixe | 55,704 % |
| ÉCHO fixe | 55,633 % |
| Alternance mécanique | 55,672 % |
| Tirage indépendant calibré en TRAIN | 55,607 % |
| Mêmes frontières, durée et censure seules | 55,674 % |

Le candidat ouvre presque la moitié de ses fragments en RUPTURE (**49,84 %** parmi les fragments émis), contre 50,03 % pour le hasard calibré. Durées moyennes 2,92 h et 2,93 h respectivement, sans présumer une égalité de distributions. Le découpage principal émet 14 625 mots et 408 censures, et change 503 décisions. **−0,138 point** contre CUT, IC descriptif apparié mensuel **[−0,247 ; −0,031]**. Brier 0,245644 contre 0,245642 ; TRAIN court 55,553 %. Ce routage simple ne mérite pas d'être promu. Il ne teste pas un choix appris par régime, et ne réfute donc pas toutes les grammaires dynamiques.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/routeshape_h1_943.py) · [Agrégats](metrics.json). Deux relectures CPU identiques, contrôle du parseur GRAM et de l’invariance à la troncature. Pas de nouveau prix ni de réserve. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/routeshape_h1_943.py out/route`.
