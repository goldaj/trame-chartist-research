# J+1 · Les deux derniers verdicts ne fiabilisent pas la prochaine direction

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Vrai/faux des deux dernières directions TWIN déjà notées | 54,374 % | 54,466 % |
| Deux dernières directions réalisées, sans verdict | 57,745 % | 52,192 % |
| Verdicts retardés de deux jours | 52,775 % | 57,261 % |

Le bras principal fait 30 corrections pour 36 nouvelles erreurs en 2020 et 34 pour 38 en 2021. Les faibles gains ponctuels des témoins ne se répètent pas et leurs intervalles appariés par mois recouvrent zéro dans leur bonne année. Le Brier des verdicts récents baisse en 2021 (0,249911→0,248410) mais augmente en 2020. Les quatre jours requis sont disponibles sans trou sur les deux lots. Mutation d’une vérité future et précontrôle UTC réussis. L’expérience ne disqualifie pas la boucle « prédire, noter, apprendre » ; elle écarte ici le motif très court des erreurs comme critère de choix de la prochaine direction.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py` avec le parent `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`. Réserve fermée.
