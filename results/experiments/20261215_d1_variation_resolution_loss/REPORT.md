# J+1 : le contraste passé/récent de pertes de résolution n’aide pas

Réduire la trajectoire à des groupes de 3 ou 6 heures masque une partie des allers-retours. Les deux variables testées décrivent le contraste de perte entre les deux moitiés de la journée. La fixture préserve le net et l'amplitude mais déplace les allers-retours ; le test UTC et le test de troncature causale passent. Le témoin intervertissant les blocs centraux modifie au moins une des deux variables sur 360/366 et 362/365 fenêtres.

| BA | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Commun avec pertes sans récence | 57,640 % | 54,588 % |
| Contraste réel | 56,566 % | 53,477 % |
| Contraste témoin | 56,777 % | 54,615 % |

Le contraste réel répare/dégrade 20/20 puis 15/23 décisions. La base agrégée progresse ponctuellement en 2020 (+0,987 point, intervalle [−1,293 ; +3,406]), pas en 2021 (−1,110, [−4,300 ; +1,880]). Les Brier de la variante orientée temporellement s'améliorent légèrement face à TWIN (0,24261/0,24937 vs 0,24326/0,24991), mais pas face à la base agrégée. Pas de meilleur modèle sélectionné ni d'accès à la réserve. Rejeu après le précontrôle UTC : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py>`. [Protocole](PROTOCOL.md), [métriques](metrics.json).