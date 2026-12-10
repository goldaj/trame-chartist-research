# VALID · Associer deux grammaires rares augmente surtout le plafond théorique

On fusionne les décisions gelées : un seul mot fermé utilise sa grammaire, deux mots fermés donnent la moyenne des deux scores, aucun mot laisse le repère inchangé. Aucun poids ajusté. Les mêmes dates, labels et seuils ont été vérifiés à chaque horizon.

| Paire | Couverture de l’union | Les deux ferment | Score réel contre repère | Plafond si parfait sur l’union |
|---|---:|---:|---:|---:|
| FORMCUBE et BITGAIN H+1 | 4 573 / 43 800 | 85 | 55,724 % contre 55,714 % CUT | 60,218 % |
| CHORDTRI et WICKSHIELD J+1 | 353 / 1 826 | 6 | 53,961 % contre 54,521 % TWIN | 63,310 % |

Le plafond suppose de réparer toutes les erreurs du repère sur l’union sans en introduire. Même avec la couverture des deux grammaires, atteindre 60 % demanderait de prendre **95,16 % du gain pondéré maximal** à l’heure et **62,34 %** à la journée. Le score horaire reste dans l’intervalle d’incertitude (Δ +0,009 point, IC [−0,036 ; +0,054]); le quotidien recule (Δ −0,559 point, IC [−1,577 ; +0,356]). Ni le mélange ni le plafond ne sont un résultat indépendant. Prioriser un test où les fragments ouverts interviennent sur la cohorte entière.

Deux relectures CPU identiques après tri des clés JSON ; réserve fermée. Rejouer les quatre expériences pour reconstruire les archives privées nécessaires, puis lancer `PYTHONPATH=. python research/trame_parallel/valid_sparse_union.py`.
