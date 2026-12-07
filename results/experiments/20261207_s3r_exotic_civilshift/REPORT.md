# H1-258 CIVILSHIFT — heure civile et changement saisonnier

[Protocole](../../../research/s3r_exotic/PROTOCOL_258_CIVILSHIFT.md) · [Code](../../../research/s3r_exotic/civilshift_h1_258.py) · [Métriques](metrics.json)

Huit champs : quatre phases conventionnelles de semaine à New York et Londres, plus leurs interactions avec la marge CUT. Il ne s'agit pas de calendrier d'ouverture boursière : aucun contrôle de jour férié, et les créneaux sont définis par l'expérience. Historiques des fuseaux épinglés avec empreinte. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Heures civiles | 55,669 % | 0,245640 | 214 |
| Heures d'hiver fixes | 55,687 % | 0,245628 | 212 |
| Heures d'été fixes | 55,646 % | 0,245634 | 242 |

Calendrier variable différent sur 6460 lignes du témoin hiver et 3980 du témoin été. Différence −0,046 point contre CUT, intervalle 95 % apparié [−0,112 ; +0,025] point et 23 mois gagnés sur 59. Aucun gain du calendrier civil, témoin hiver meilleur dans les deux métriques. Les 214 bascules pèsent 0,489 % en score équilibré. Ne pas élargir.

Tests fuseaux en hiver/été, passage désynchronisé et week-end ; deux replays identiques pour les métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.civilshift_h1_258 --out exotic258`.
