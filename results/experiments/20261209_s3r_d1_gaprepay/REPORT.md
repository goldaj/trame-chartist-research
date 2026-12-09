# D1-793 · GAPREPAY

Une pause de deux minutes ou plus sans transaction sur **Bitstamp** pose une dette : attendre autant de minutes négociées consécutives avant de fermer. Le mot apparaît sur **91,7 % des jours TRAIN 2013–16** mais seulement **23,9 % en 2017–21** (437 jours). Davantage de données anciennes ne signifie donc pas davantage d’exemples du même régime. La direction atteint **53,817 % contre 54,521 % pour TWIN** : −0,703 point (IC 95 % par blocs mois [−1,681 ; +0,278], 84 choix modifiés).

| Coupe | Émissions MONITOR | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Remise en activité consécutive M1 | 437 | 53,758 % | 53,817 % |
| Remise en activité avec pauses permises | 447 | 54,080 % | 53,877 % |
| Première bougie de reprise | 447 | 54,216 % | 54,224 % |
| Remise en activité consécutive M5 | 2 | Non ajusté | 54,571 % |
| TWIN | — | 54,521 % | 54,521 % |

La coupe M1 existe dans 86,7 % des cas ajoutés de 2013–14 et 96,9 % en 2015–16, contre 23,9 % dans MONITOR. Ces taux varient avec la durée à la fois de l’arrêt et de la reprise ; ils ne sont pas un taux général de liquidité. L’écart 2013–16 contre 2015–16 est de +0,059 point (IC [−0,283 ; +0,416]). En M5, le +0,051 point brut vient d’une seule décision sur deux fermetures, pas d’une amélioration établie. Une bougie manquante n’est jamais convertie en zéro volume.

[Protocole](PROTOCOL.md) prépublié (`c017633f476c2eaecc1fa41083d7ae4cb7a57cbe`), [code et fixtures](../../../research/token_grammar/gaprepay_d1_793.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`38ddf96f8908117a03a27a4b02ad01460e83069c72187644000f739052a1b995`) et des sorties privées (`efd314476ec8fbd34df58114701d097adda408cc7e51d535089cf533732052dd`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.gaprepay_d1_793 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
