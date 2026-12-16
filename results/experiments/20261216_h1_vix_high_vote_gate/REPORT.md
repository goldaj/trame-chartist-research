# H+1 — Le niveau VIX ne stabilise pas le vote des trois formes

| Précision directionnelle équilibrée | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote majoritaire non filtré | 56,486 % | 53,755 % |
| Vote autorisé si VIX30 >24 | 56,464 % | 53,872 % |
| Filtre à cinq séances de retard | 56,528 % | 53,762 % |

En 2020, 5 736 heures autorisées, mais seulement 459 directions changées (213 bonnes modifications, 246 mauvaises), −0,367 point face à CUT [−0,724 ; −0,032]. En 2021, 960 heures autorisées, 158 changements (82 bons, 76 mauvais), +0,065 point [−0,153 ; +0,281]. Les 49 et 47 heures d’écart entre nombres d’ouvertures du vrai filtre et du témoin sont publiées, pas effacées par pondération. La disponibilité complète de l’indicateur avec le retard fixé ne signifie pas que l’état est actif.

La direction est le vote à la majorité, le Brier évalue la moyenne probabiliste ; le signe de cette moyenne peut différer du vote. Les probabilités du filtre sont plus mauvaises que CUT en 2020 (0,244507 vs 0,244244), légèrement meilleures en 2021 (0,248057 vs 0,248220), sans preuve de gain directionnel. Ne pas déplacer le seuil au vu de ces dates.

Rejeu `PYTHONPATH=. python check.py entrelacs.py chiral.py phase.py parent.py loader.py dossier_vix`. Seuil conservateur de disponibilité : dates appariées, avant-veille UTC à l’origine et âge ≤5 jours, pas de réception mesurée. Parents comme dans le [menu gelé](../20261216_valid_h1_shape_menu_oracle/REPORT.md), données et empreintes comme dans le [pilote J+1](../20261216_d1_vix_curve_pressure_gate/REPORT.md). Aucun fit ni réserve.
