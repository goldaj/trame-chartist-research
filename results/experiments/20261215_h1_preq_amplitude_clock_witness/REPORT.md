# H+1 — Le niveau d’amplitude récent compte plus que le créneau UTC

Sur 17 520 heures par période, la tête directionnelle CUT ne change jamais. Tous les bras émettent avant clôture et donnent la probabilité d’un token de sens × amplitude. Seul l’historique utilisé pour la taille du mouvement varie.

| Période | Taux TRAIN figé | Compteur 90 j | + créneau de 6 h | + créneau et week-end |
|---|---:|---:|---:|---:|
| 2018–19 | 27,35 % | **40,72 %** | 40,29 % | 40,42 % |
| 2020–21 | 25,43 % | 33,98 % | 33,74 % | 34,04 % |

Le top-1 exact du compteur 90 j gagne **13,37 points** [9,11 ; 17,29] et **8,55 points** [5,81 ; 11,32] sur le témoin figé, avec log-loss conditionnelle en baisse sur les deux lots. Ce marqueur figé est délibérément simple ; ces gains ne sont pas un dépassement de Mouvement ni de CUT. Le calendrier découpé en quatre n’aide pas ; le croisement week-end améliore seulement un peu la log-loss récente (gain 0,00185, IC [−0,00022 ; +0,00406]), ni répliqué ni établi.

**Décision :** garder le compteur d’amplitude causal à 90 jours comme contrôle fort en plus de CUT, sans ajouter cet effet horaire. La direction reste à **57,27 %** et **55,31 %** sur les deux lots locaux. Réserve fermée ; pas d’usage financier. [Protocole avant mesure](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
