# D1 · Le découpage par dette de direction ne dépasse pas le témoin continu

1 826 clôtures cibles 2017–21 ; 1 706 ajustements après le minimum TRAIN. Chaque origine utilise exactement les 24 clôtures de H−23 à H, aucune postérieure. Même seuil TWIN, Ridge et origines pour les cinq bras.

| Bras | Précision équilibrée | Brier | Réparées / dégradées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Descripteurs continus de la journée | 54,224 % | 0,247753 | 5 / 11 |
| Seuil de dette, ordre réel | 53,419 % | 0,247844 | 47 / 68 |
| Même découpage sans durée | 53,944 % | 0,247768 | 48 / 59 |
| Même découpage en ordre inverse | 53,673 % | 0,247714 | 66 / 82 |

Le découpage ordonné perd 0,805 point face au témoin continu (IC95 mensuel [−1,984 ; +0,408]) et ne bat pas le trajet inversé. Enlever la durée récupère 0,526 point sans dépasser TWIN. La fixture montre bien que deux trajets de mêmes marges peuvent produire des frontières différentes ; cette distinction ne donne pas de gain directionnel ici.

La fenêtre utilise des horodatages de **clôture**, avec vérification par mutation H+1 et reconstruction des labels. Le script local du contrôle extrema réutilisé comme gabarit prend H−24 à H−1 avec ce même chargeur ; ce retard est causal mais n'est pas la journée UTC complète. Les résultats ne sont pas assimilables à un rejeu du score historique extrema ; l'expérience ne modifie aucun résultat historique. Un audit séparé peut en délimiter le périmètre. Réserve fermée, aucune donnée ni prévision par date publiée.
