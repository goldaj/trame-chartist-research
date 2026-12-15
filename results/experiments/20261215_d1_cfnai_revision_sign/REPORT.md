# J+1 · Le signe des révisions du CFNAI n'améliore pas TWIN de façon stable

Une révision est l'écart, tel qu'affiché dans le [communiqué d'époque de la Fed de Chicago](https://www.chicagofed.org/-/media/publications/cfnai/2020/cfnai-january2020-pdf.pdf), entre la valeur du mois précédent révisée et sa première estimation. Elle n'est ni la variation du mois courant, ni une surprise par rapport à un consensus. Le pilote utilise 36 éditions de 2019 à 2021, en appliquant une règle fixe à partir du premier minuit UTC après publication.

| Précision équilibrée | 2019 exploratoire | 2020 | 2021 |
|---|---:|---:|---:|
| TWIN | 52,22 % | 56,70 % | 55,84 % |
| Signe de la nouvelle révision | 54,13 % | 57,02 % | 55,08 % |
| Signe de l'édition précédente, mêmes fenêtres | 50,52 % | 56,49 % | 53,10 % |
| Révision courante retardée de sept jours | 52,80 % | 55,37 % | 56,73 % |

Le signe direct répare 18 erreurs et en crée 17 sur 2020 ; puis 16 et 19 sur 2021. Écarts respectifs +0,32 point [−3,63 ; +4,45] et −0,76 point [−3,20 ; +1,88] par blocs mensuels. Le témoin à sept jours gagne en 2021 quand le direct perd. Il n'y a pas d'amélioration directionnelle ou de Brier répliquée. Les 84 puis 77 jours actifs viennent de **12 et 11 éditions**, et ne représentent pas autant d'observations macro indépendantes.

Prévisions TWIN et fichiers de parutions épinglés. Mutation des parutions futures et test de l'origine le lendemain validés. Rejeu `python check.py <TWIN.npz> <vintages_2019.json> <vintages_2020.json> <vintages_2021.json>`. Pas de fit, de reprise des seuils, d'ordres ni de réserve. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).