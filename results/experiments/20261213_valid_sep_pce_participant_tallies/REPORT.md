# VALID · Les indices de risque PCE de 2020 se reconstruisent à partir des éditions d’origine

Deux informations différentes : le biais de risque mesure **(hausse − baisse)/participants** ; l’incertitude **(plus élevée − plus faible)/participants**. Elles ne sont ni l’inflation observée ni une prévision de l’inflation future du marché.

| Édition | Risque baisse / équilibré / hausse | Incertitude moins / similaire / plus | Biais / incertitude |
|---|---:|---:|---:|
| [Juin 2020, publié le 1er juillet](https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20200610.pdf#page=26) | 13 / 4 / 0 | 0 / 0 / 17 | −0,76 / 1,00 |
| [Septembre 2020, publié le 7 octobre](https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20200916.pdf#page=25) | 11 / 5 / 1 | 0 / 1 / 16 | −0,59 / 0,94 |
| [Décembre 2020, publié le 16 décembre](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20201216.htm) | 9 / 7 / 1 | 0 / 3 / 14 | −0,47 / 0,82 |

Les barres entières de juin et septembre ont été lues dans les graphiques originaux, puis contrôlées contre les tableaux de décembre. Les trois sommes sont de 17 ; les deux indices par édition reproduisent les figures 4.D/4.E après arrondi. Le PCE en décembre est tiré du tableau accessible, mais son heure est celle du [PDF et du communiqué](../20261213_world_fomc_sep_clock_cutover/REPORT.md), pas la coquille EDT de la transcription. La trajectoire historique redessinée en décembre ne prouve pas l'heure de ses anciennes valeurs ; ici seules trois éditions sont contrôlées en premier millésime. Coder séparément risque et incertitude, sans transformer juin→septembre→décembre en une tendance BTC. Aucun fit ni réserve. [Comptes et horloges](tallies.json) · [Vérification](check.cjs).