# D1-196 — PENDULUM : la durée des mouvements n'améliore pas la direction

Une grammaire de six ratios pondère les rendements de hausse et de baisse par leur rang dans une suite continue de même signe. On ajoute ces champs à la référence TWIN14 et on conserve cible, cohorte et budget. Hypothèse : une hausse continue qui accélère ne laisse pas la même trace qu'une suite de petites alternances.

| Témoin / candidat | Exactitude équilibrée | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| TWIN14 gelé | 54,5206 % | 0,247736 | — |
| Impulsion (durée fixe) | 54,4697 % | 0,247738 | 1 |
| PENDULUM | 54,2578 % | 0,247709 | 9 |
| Durées décalées | 53,9952 % | 0,247745 | 9 |

1 826 clôtures cibles 2017–21 ; écarts appariés par mois. −0,263 point vs TWIN, IC 95 % [−0,572 ; +0,062] point. Une année sur cinq devant TWIN, quatre devant le contrôle décalé, mais aucune preuve de gain. Seules neuf décisions changent (0,50 % de masse équilibrée), trop peu pour modifier sensiblement l'issue à 70 %. Le Brier légèrement meilleur ne vaut pas un gain de direction.

Deux trajectoires synthétiques même clôture et multiensemble séparent le candidat et la durée fixe. L'exemple initial d'amplitudes égales ne séparait pas le décalage : une rampe fixe d'amplitudes a rendu ce contrôle discriminant, sans changer l'encodage. Échelle, futur et trou contrôlés. Deux exécutions CPU identiques (métriques et prédictions privées). Sources préexistantes, aucun téléchargement ni ouverture de réserve.

Protocole : `7c6c50231ece77ea7a877f8c97a99ed189cb4a1a`. Code `research/s3r_d1/pendulum_d1_196.py`. Commande : `python -m research.s3r_d1.pendulum_d1_196 --out daily196`. [Métriques](metrics.json).
