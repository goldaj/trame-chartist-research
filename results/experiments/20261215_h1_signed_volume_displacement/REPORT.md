# H+1 — Le volume qui accompagne un sens ne corrige pas CUT

Deux lots complets de 17 520 heures. Précision directionnelle équilibrée :

| Modèle | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT local | 57,27 % | 55,31 % |
| Correction globale par décision CUT | 57,36 % | 55,10 % |
| Signes sans le volume | 57,30 % | 55,24 % |
| Volumes inversés dans la fenêtre | 57,32 % | 55,19 % |
| Volumes correctement calés sur les signes | 57,25 % | 55,04 % |

Écarts appariés du dernier bras vs CUT : −0,023 point [−0,237 ; +0,181] puis −0,267 [−0,623 ; +0,081]. Le candidat bascule beaucoup : 293 corrections et 298 nouvelles erreurs puis 464 et 511. Le Brier baisse marginalement de 0,00048 et 0,00009, mais cela ne valide ni le seuil ni l’apport directionnel du volume. Aucun gain sur l’ordre inversé ou le témoin sans volume. Le volume total de la bougie ne distingue pas achats et ventes agressifs ; ce test ne suffit pas pour écarter un flux signé indépendant.

Troncature des entrées contrôlée, couverture complète, réponses disponibles au plus tard t−2h, pas de réserve lue. Rejouer depuis la racine des données TRAME : `flock -n ../exotic-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
