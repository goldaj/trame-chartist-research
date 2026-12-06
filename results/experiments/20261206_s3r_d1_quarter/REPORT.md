# TRAME D1-02 · QUARTER : quatre blocs de six heures

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/3437200a8c47436633304b6e523eb6092acb40d6/research/s3r_d1/PROTOCOL_02_QUARTER.md). Ajouter à COMPASS-D1 les quatre couples rendement net et variation absolue d'une journée, dans l'ordre UTC ou triés par amplitude.

| Variante | Direction du jour suivant, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| Rangs D1 | 52,29 % |
| COMPASS-D1 | 53,52 % |
| QUARTER chronologique | 53,43 % |
| QUARTER frugal, mouvements nets | 53,53 % |
| Tri par activité | 53,30 % |
| Rotation fixe | 53,43 % |

Chronologique contre COMPASS-D1 : −0,09 point (IC apparié mensuel 95 % −0,92 à +0,75). Chronologique contre tri : +0,13 point (IC −1,01 à +1,30). Le frugal ajoute seulement +0,009 point à COMPASS-D1 au point estimé. **Limite méthodologique :** la rotation fixe appliquée à tous les jours ne fait que permuter les colonnes d’une Ridge. Elle est équivalente, donc non informative comme contrôle de chronologie. Ne pas utiliser cette égalité pour conclure à l’inutilité de la chronologie. Les autres témoins ne montrent pas de gain dans cette comparaison.

Même 1 826 cibles quotidiennes UTC, cinq plis historiques 2017–21, Bitstamp BTC/USD, embargo 20 jours. Aucun jeu réservé ouvert, 70 % non atteint. Fixtures de conservation du rendement et de la variation, échelle et causalité; deux exécutions identiques octet pour octet. [Métriques et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.quarter --out daily02`

**Suite possible D1-03 :** comparer une rotation indépendante pour chaque journée (graine déterministe par date, préserve les quatre paires) à la chronologie. Tester séparément un encodage de la persistance ou de l’inversion de phase, au lieu de renommer simplement les colonnes.
