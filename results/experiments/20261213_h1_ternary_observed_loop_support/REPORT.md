# H+1 · Retour ternaire local : 679 heures, plafond 57,16 % sur 2021

8 760 heures, dont 8 758 avec huit minutes contiguës, arrêtées cinq minutes avant l’origine. CUT 53,807 % sur ce millésime (53,808 % sur le masque valide). Plafond de précision équilibrée si l'on corrige toutes les erreurs CUT sur les seules fermetures, sans jamais ajouter d'erreur ; **ce n’est pas un score prédictif**.

| Frontière | Fermetures réelles dans l’ordre / erreurs / plafond | Mot permuté à histogramme identique |
|---|---:|---:|
| Retour ajouté au préfixe | 1 162 / 510 / 59,630 % | 1 190 / 526 / 59,813 % |
| Retour observé à l’ancre | 539 / 232 / 56,458 % | 588 / 262 / 56,801 % |
| Retour observé local | 679 / 294 / 57,165 % | 722 / 327 / 57,542 % |

Le retour ajouté ferme 483 fois sans aucune boucle locale, et son état ou moment diffère de la boucle locale sur 969 heures. Le modèle hypothétique qui ne retouche CUT que sur les boucles observées ne peut atteindre 60 % **sur ce lot**. L'ordre observé ne donne même pas plus de couverture d'erreurs que la permutation fixe ; ce n'est pas un test de classement des erreurs. Ne pas retoucher la durée pour dépasser le plafond sur les mêmes données. Un état de fragment ouvert ou un autre canal d’information serait une hypothèse différente.

[Protocole](PROTOCOL.md) · [Code](coverage.py). Depuis le cache de recherche, `OPENBLAS_NUM_THREADS=1 python coverage.py`. Deux sorties identiques, aucun ajustement, prix ou résultat individuel publié, aucune réserve.
