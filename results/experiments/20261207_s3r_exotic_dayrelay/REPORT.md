# H1-256 DAYRELAY — la prévision du jour comme contexte horaire

[Protocole](../../../research/s3r_exotic/PROTOCOL_256_DAYRELAY.md) · [Code](../../../research/s3r_exotic/dayrelay_h1_256.py) · [Métriques](metrics.json)

Utiliser le score TWIN D1 déjà calculable en début du jour UTC et sa marge pondérée par le temps restant, jamais le résultat quotidien. Source TWIN38 gelée et vérifiée : train annuel antérieur aux origines de chaque pli. Délai conventionnel d'une heure ; pas d'usage à minuit ni sans appariement exact du jour et de la veille. 41 952 origines admissibles et 40 596 réellement ajustées, sur 43 800 origines Bitstamp H1 2017–21.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| DAYRELAY | 55,751 % | 0,245561 | 715 |
| Prévision émise la veille | 55,639 % | 0,245609 | 566 |
| Marge du jour sans signe | 55,694 % | 0,245641 | 128 |

Écart brut +0,036 point contre CUT, intervalle apparié mensuel 95 % [−0,089 ; +0,158] point et 26 mois gagnés sur 58. Le léger mieux en Brier (−0,033 % relatif) est descriptif. Aucun gain directionnel robuste ni nouveau modèle de référence. Changements sur 1,63 % du poids équilibré, insuffisants à eux seuls pour atteindre 60 %. Ne pas sélectionner sur une sous-cohorte.

Tests origine/délai, veille exacte, trou et prévision future sans effet sur les heures passées ; deux passages identiques pour les métriques et prédictions privées. Aucun accès aux années réservées, aucune donnée par cas publiée. Rejouer avec CUT54 et TWIN38, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.dayrelay_h1_256 --out exotic256`.
