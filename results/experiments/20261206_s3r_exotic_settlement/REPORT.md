# H1-155 · SETTLEMENT

**Les derniers taux de financement réglés n’améliorent pas la direction du spot H1.** Sous ce protocole, **55,699 % contre 55,714 %** pour CUT (−0,015 point, IC mensuel apparié 95 % [−0,060 ; +0,029]). Sur les 16 080 origines où une correction est permise, 55,237 % contre 55,277 %. Le score global garde les 43 800 origines, sans abstention et à seuil constant. Le candidat change 122 décisions.

| Variante | Sur les 43 800 origines | Heures ajustables | Brier global |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 55,277 % | 0,245642 |
| Taux réglés du perpétuel | 55,699 % | 55,237 % | 0,245660 |
| Même taux retardés d'un jour | 55,685 % | 55,199 % | 0,245645 |
| Même encodage sur le spot H8 | 55,631 % | 55,052 % | 0,245634 |

17 429 heures étaient éligibles, mais 16 080 seulement disposaient d’au moins 720 exemples appariés assez anciens pour calibrer les résidus. On réutilise [les 24 mois d'archives vérifiées D1-80](../20261206_s3r_d1_funding/REPORT.md), sans téléchargement, taux d'un **dérivé** séparés de la cible **spot**. La marge de 2 h sur l’heure nominale absorbe la tolérance d'horodatage de 60 s. Canaux mis à jour mensuellement sans changer CUT ; une seule année gagnante face à la référence et seulement deux années de couverture. Pas de preuve de dépendance, de coût imminent ou de rentabilité.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_155_SETTLEMENT.md) · [Code](../../../research/s3r_exotic/settlement.py) · [Agrégats et empreintes](metrics.json). Fixtures de disponibilité, trou, échelle et causalité passées, deux exécutions identiques. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.settlement --private funding_sources --out exotic155`. Réserves intactes et aucune action de marché.
