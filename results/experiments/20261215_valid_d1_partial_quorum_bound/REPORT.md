# VALID : une troisième voix parfaite ne peut pas sauver ce quorum J+1

La règle est celle du [pilote à trois familles](../20261215_valid_d1_three_family_consensus/PROTOCOL.md) : deux voix au moins pour faire basculer TWIN. Les deux branches prix/volume ont été rejouées avec leurs scripts publiés, seuils et cibles comparés à l'identique. La troisième voix peut modifier la direction seulement lorsque les deux autres se contredisent. Elle est laissée libre même de consulter la réponse pour obtenir une borne exacte, pas un score de prévision.

| Cohorte | Décisions encore modifiables | Deux voix (défaut) | Pire troisième voix | Meilleure troisième voix |
|---|---:|---:|---:|---:|
| 2020, 366 jours | 28 | 60,009 % | 55,467 % | 63,044 % |
| 2021, 365 jours | 21 | 54,334 % | 50,736 % | **56,527 %** |
| Ensemble, 731 jours | 49 | 57,294 % | 53,158 % | **59,902 %** |

Le plafond commun est calculé avec les poids des classes globaux, pas par moyenne des deux BA annuelles. Sur les 21 désaccords en 2021, huit seules bascules peuvent corriger TWIN et treize peuvent le dégrader. L'année 2021 et même l'ensemble restent sous 60 %, quel que soit **l'expert ajouté** à ces deux branches gelées, sous cette règle. L'expérience avec le Nasdaq effectivement présent n'a pas été réalisée ; ce résultat ne borne ni la moyenne des trois scores, ni une autre règle, ni un menu différent. Pour la recherche de 60 %, abandonner ce quorum précis : récupérer l’archive n’est plus un préalable pour l’écarter. Réserve intacte. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu via `check.py <preflight_two.py> <prix/check.py> <volume/check.py> <Nasdaq/check.py> <socle/check.py> <argument archive non lu>`.