# J+1 : la seule fenêtre de parution CFNAI plafonne à 57,368 %

Sur les **1 826 jours** canoniques, TWIN **54,521 %**. Si un arbitre connaît déjà les réponses, et répare toutes les erreurs après 35 parutions correctement alignées, sans aucun dégât :

| Fenêtre | Origines | Erreurs réparables | Plafond | Placebo P5 / médiane / P95 |
|---|---:|---:|---:|---:|
| 1 jour | 35 | 18 | 55,529 % | 55,217 / 55,444 / 55,690 % |
| 3 jours | 105 | 52 | 57,368 % | 56,658 / 57,072 / 57,462 % |

Garde : date de parution New York +2 jours sur la grille UTC. Utiliser (à tort) la date de construction rendrait éligibles **35** puis **99** origines avant la vraie garde. Toutes les fenêtres réelles sont complètes ; le témoin de même mois/jour de semaine peut avoir 103–105 jours uniques à cause de chevauchements. Ce plafond ne démontre ni un effet à la publication, ni une borne pour un régime macro continu, seulement l’insuffisance structurelle de ces fenêtres pour 60 %. Aucun fit ni valeur d’indice lue, aucune réserve. Rejeu `python check.py <CFNAI_realtime_officiel.xlsx> <TWIN_pre_2022.npz>`, empreintes dans le code.