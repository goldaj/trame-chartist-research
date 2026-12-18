# BTC J+1 : analogues des erreurs déjà observées

**Abandon de cette règle de correction.** Récupérer les 32 jours les plus proches par leur trajectoire horaire puis corriger TWIN avec leurs erreurs passées donne de moins bons résultats qu'une correction basée sur le score TWIN seul, elle-même inférieure à TWIN. La version en ligne ne récupère pas l'écart.

| Variante | Mémoire figée TRAIN | Mémoire enrichie après clôture |
|---|---:|---:|
| Trajectoire ordonnée | 50,810 % | 49,309 % |
| Rendements triés, sans ordre | 50,482 % | 52,085 % |
| Score TWIN seul | 53,543 % | 54,671 % |
| TWIN sans correction | 56,317 % | 56,317 % |

Trajectoire ordonnée en ligne : 102 corrections contre 141 erreurs ajoutées ; −7,008 points d'exactitude équilibrée [−10,866 ; −3,392] par bootstrap hebdomadaire 95 %. Le meilleur témoin en ligne, score seul, reste à −1,646 point [−4,387 ; +1,322] contre TWIN. Ni le résultat ni ce témoin n'établissent un gain. Ce test ne mesure pas toutes les distances ou tous les réglages possibles.

[Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). 1 092 jours TRAIN 2017–2019, mêmes 731 jours MONITOR 2020–2021, labels reproduits et dates de clôture des voisins vérifiées. La mémoire en ligne ne lit les labels de MONITOR qu'une fois clos et exclusivement pour les prévisions suivantes. Réserve 2022–2026 non ouverte.
