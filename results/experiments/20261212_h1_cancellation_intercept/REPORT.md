# H1 — L'intercept explique l'essentiel de la baisse, mais le retirer ne crée pas de gain

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Les 35 040 heures cibles BTC/USD Bitstamp 2018–21 et les probabilités gelées CUT n'ont pas changé. Le bras complet reproduit le calcul du pilote à une tolérance absolue de 10⁻¹⁴. Delta en points de précision équilibrée, bootstrap apparié mensuel 95 %.

| Bras | BA | Gain vs CUT (IC95 %) | Rappel non-hausses / hausses | Brier |
|---|---:|---:|---:|---:|
| CUT | 56,282 % | — | 55,39 / 57,17 % | 0,244899 |
| Décalage constant par pli uniquement | 55,679 % | −0,603 [−0,985 ; −0,256] | 48,10 / 63,26 % | 0,245705 |
| Pentes centrées, sans le décalage | 56,181 % | −0,100 [−0,327 ; +0,108] | 55,25 / 57,11 % | 0,245055 |
| Grammaire et intercept | 55,712 % | −0,570 [−1,045 ; −0,176] | 48,04 / 63,38 % | 0,245881 |

Le décalage (+3,76 points de probabilité en 2018, puis +0,68/+0,35/+0,29) favorise exclusivement les hausses : **1 083 hausses corrigées**, **1 258 non-hausses dégradées**. Il reproduit **1 914/2 527** bascules (75,74 %) du modèle entier, et sa pénalité de BA est comparable à celle du modèle entier. Sans décalage, le signal propre aux pentes répare encore 527 erreurs mais en ajoute 562. BA annuelle sans décalage : 57,019 / 57,220 / 57,065 / 53,530 %, contre 57,288 / 57,282 / 56,830 / 53,807 % pour CUT. L'asymétrie disparaît, pas le plafond. Rien à retenir comme candidat.

Pour les prochaines grammaires : lorsque l'objectif est la précision **équilibrée**, isoler le déplacement de seuil ou l'intercept de calibration avant d'attribuer des bascules aux tokens ; toujours vérifier les rappels par classe. Cela ne remet pas en cause CUT ni n'autorise une réoptimisation sur cet historique. Rejouer avec le [module H1 épinglé](https://github.com/goldaj/trame-chartist-research/blob/cf707e0d553f423a6e2ac5e6562ed657ea1e7407/results/experiments/20261212_h1_cancellation_clock_pilot/check.py) enregistré en `h1_pilot.py` à côté de `check.py` depuis la racine des entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Aucun prix, cas individuel ou résultat réservé publié.