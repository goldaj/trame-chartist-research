# VALID J+1 : rééquilibrer améliore le témoin d’accord, pas le plafond ni TWIN

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [seuils déjà gelés](../20261215_d1_preq_causal_direction_calibration/REPORT.md). Même paire de scripts amont en entrée.

| Cohorte | Oracle natif | Oracle médiane | Vote causal natif | Vote causal médiane | TWIN |
|---|---:|---:|---:|---:|---:|
| 2018–19 (730 j) | 82,63 % | 81,13 % | 49,60 % | 49,06 % | 51,32 % |
| 2020–21 (731 j) | 81,19 % | 80,22 % | 52,76 % | 55,02 % | 56,32 % |

Le vote causal modifie TWIN seulement si Intervalles et Volume signé sont d’accord contre lui. En 2020–21, il répare **110** erreurs et en crée **116** avec médiane, contre **123 / 132** en natif. À l’oracle, la médiane réduit les réparations disponibles de 190 à 177. Une rotation des deux colonnes ensemble au sein des mois et du côté TWIN préserve les fréquences et leur accord. Le vrai oracle médiane dépasse son témoin de **+2,03 points** en 2020–21, mais s’en écarte de **−1,38 point** en 2018–19. Résultat similaire avec seuils natifs (+1,74 / −0,82). Donc la localisation du résidu reste dépendante de la période. Les jours où les trois sont déjà d’accord ne permettent aucune correction de TWIN ; leur exactitude est traitée uniquement en diagnostic dans le JSON.

Aucun modèle ni règle d’accord ne bat TWIN sur l’une de ces cohortes. Le gain du token exact ne devient pas un gain directionnel. Réserve 2022–2026 fermée.
