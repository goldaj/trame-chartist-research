# J+1 — Le signe du risque de contraction SPF ne corrige pas TWIN

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json) · [Registre](../20261213_world_spf_recess_2017_2021_register/register.json)

| Bras, mêmes 1 826 jours | Fenêtre 7 jours (119 jours actifs) | Fenêtre 30 jours (510 actifs) |
|---|---:|---:|
| TWIN | 54,521 % | **54,521 %** |
| Révision à trimestre identique | 54,114 % | 51,752 % |
| Variation à horizon glissant | **54,648 %** | 53,047 % |
| Révision du bulletin précédent | 54,335 % | 52,854 % |
| Calendrier seul, toujours hausse dans la fenêtre | 54,191 % | 52,584 % |
| Plafond de correction parfaite (pas un score) | 57,690 % | 66,641 % |

Le signe de la révision pour un même trimestre perd aux deux fenêtres et dans les deux périodes 2017–19 / 2020–21. À 7 jours, 31 réparations et 35 nouvelles erreurs ; à 30 jours, 132 et 167. Le glissant ne gagne que **0,127 point à 7 jours** (29 réparations, 26 dégradations) sur 17 émissions ; ce n’est ni une confirmation ni un motif pour choisir la fenêtre après coup. À 7 jours, même un sélecteur parfait sur ce masque **ne peut pas atteindre 60 %**. À 30 jours la couverture ne rend pas la règle utile ; un autre mécanisme requerrait son protocole propre.

17 éditions ont des champs non nuls communs : T1 2017 manque de comparaison précédente glissante, T4 2020 glissant nul, T4 2021 horizon suivant non utilisé. Première origine quotidienne : deuxième minuit UTC après la date New York de la parution ; repli strict à TWIN ailleurs. Aucune hypothèse de réception intrajournalière. Contrôle du SHA de TWIN et de la succession des dates, deux replays identiques, aucun ajustement, 2022–26 intact. Rejouer : `python run.py ARCHIVE_LOCALE_TWIN ../20261213_world_spf_recess_2017_2021_register/register.json`.
