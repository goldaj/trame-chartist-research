# H1-180 · HAMMING

**55,603 %** de précision équilibrée contre **55,714 %** pour CUT ; écart −0,112 point, IC 95 % apparié mensuel [−0,211 ; −0,012] point. HAMMING ne bat CUT dans aucun des cinq plis. Il dépasse le témoin de phase en score ponctuel mais pas le témoin doux.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Mot le plus proche | 55,603 % | 0,245649 |
| Quatre poids doux | 55,678 % | 0,245639 |
| Fenêtre tournée de deux heures | 55,553 % | 0,245665 |

455 décisions changées (1,040 % de masse équilibrée), trop peu pour combler 4,286 points sur cette cohorte, même toutes corrigées. Les coordonnées forment un simplexe de rang trois dans chaque bras. Sur les quatre mots du dictionnaire, chacun à histogramme identique (quatre + et quatre −), chaque faute unique possible est corrigée ; la fixture mesure la stabilité du code, pas la qualité de la prédiction de prix. Prix plat, échelle et mutation future vérifiés. CUT et replay bit à bit. Aucun score confirmatoire, aucune période réservée ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_180_HAMMING.md) · [Code](../../../research/s3r_exotic/hamming.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.hamming --manifest input-manifest.json --out exotic180`. Reconstituer auparavant CUT H1-54.
