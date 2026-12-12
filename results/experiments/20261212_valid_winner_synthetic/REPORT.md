# VALID : à vrais scores égaux, le maximum exploratoire croit avec le nombre d'essais

Témoin synthétique uniquement. 1 000 campagnes de 180 jours ; classes exactement équilibrées par mois. Tous les candidats ont une BA attendue de 55 %, erreurs corrélées via la météo mensuelle et un parent partagé. Le même index gagnant reste gelé dans la réplique indépendante.

| Variantes explorées | BA du gagnant moyenne, MONITOR | Franchit 60 % brut | Borne naïve ≥60 % | BA moyenne en réplique | Borne ≥60 % en réplique |
|---|---:|---:|---:|---:|---:|
| 1 fixé | 55,07 % | 14,6 % | 1,4 % | 54,93 % | 1,1 % |
| 16 | 59,66 % | 50,1 % | 7,8 % | 55,05 % | 1,1 % |
| 128 | 61,74 % | 70,5 % | 16,8 % | 55,06 % | 1,1 % |

Même bootstrap par mois sur le même lot : il ne corrige pas la sélection du maximum parmi des variantes. Six blocs donnent en outre des queues instables : ne pas lire ces pourcentages comme un taux nominal applicable à TRAME. Ce contrôle ne connaît ni le nombre effectif de modèles TRAME, ni leurs effets, ni leur corrélation réelle. Il justifie la règle existante : publier l'exploration, geler un candidat avant répétition indépendante, et garder la réserve fermée tant qu'il n'y a pas de motif de confirmation. Reproduction `OPENBLAS_NUM_THREADS=1 python check.py`.
