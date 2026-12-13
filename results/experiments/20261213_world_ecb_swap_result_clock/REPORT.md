# WORLD — Les résultats BCE ont une horloge distincte de l’annonce

Suite au [contrôle adjudications/bilan](../20261213_world_swap_award_stock_separation/REPORT.md), retrouver la publication prévue dans l'avis BCE du 16 mars 2020 et la structure d'une fiche d'adjudication originale.

| Opération | Début annoncé | Fermeture des soumissions | Résultats prévus / affichés |
|---|---|---|---|
| USD 84 j, 18 mars 2020 | 09h15 CET / 08h15 UTC | 09h45 CET / 08h45 UTC | 10h50 CET / 09h50 UTC (prévu) |
| Début des adjudications USD courtes quotidiennes, 23 mars | 09h15 CET / 08h15 UTC | 09h45 CET / 08h45 UTC | 10h50 CET / 09h50 UTC (prévu) |
| USD 84 j, fiche 20200060, 15 avril | — | — | 10h50:00 affiché sur la fiche ; UTC non vérifié ici |

Confondre annonce et adjudication avancerait le montant du 18 mars de **95 minutes** avant même tout retard de publication réel. Sur grille H+1 avec garde d'une heure, l'origine admissible théorique passerait de 10h UTC pour le calendrier à 11h UTC pour un résultat publié conformément à l'horaire. Le test doit distinguer champs de calendrier et de montant. L'heure de réception historique du montant du 18 mars reste non vérifiée. Le 15 avril est après le changement d'heure européen : ne pas soustraire systématiquement une heure à une fiche dont le fuseau n'est pas explicite. Pour étendre, commencer par identifier les notices individuelles dans le CSV de la BCE, filtré avant 2022, récupérer le bloc adjudication et confirmer le fuseau à deux saisons face aux avis publics. Aucun fit.

Sources : [avis BCE des 16 et 20 mars](https://www.ecb.europa.eu/mopo/implement/omo/html/communication-history.fr.html), [fiche 20200060](https://www.ecb.europa.eu/mopo/implement/omo/html/20200060.fi.html), [index du CSV](https://www.ecb.europa.eu/mopo/implement/omo/html/top_history.en.html).
