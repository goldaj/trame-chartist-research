# WORLD · Bilan Fed H.4.1 : moyenne hebdomadaire ≠ niveau de fin de semaine

Contrôle de définition et de disponibilité, sans BTC, fit ni réserve. Échantillon de qualification : les cinq éditions de décembre 2021, chacune comparée à l’édition archivée précédente (six éditions en tout). Hypothèse : utiliser indifféremment la variation de la moyenne et celle du niveau du mercredi peut inverser une grammaire de liquidité. Contrôle : refaire la comparaison sur deux lignes du **même tableau 1**, sans mélanger avec les totaux comptables des tableaux 5/6. Sources primaires : liens d’édition ci-dessous et [calendrier Fed](https://www.federalreserve.gov/newsevents/2021-december.htm).

Soient (A_i) la moyenne des chiffres quotidiens de l’édition (i), (W_i) le chiffre du mercredi. Calculer (Delta A=A_i-A_{i-1}), (Delta W=W_i-W_{i-1}), comparer leurs signes ; la variation hebdomadaire publiée sert de contrôle de transcription pour (Delta A). Variations en millions USD.

| Édition H.4.1 | Crédit Fed ΔA | Crédit Fed ΔW | Soldes de réserve ΔA | Soldes de réserve ΔW |
|---|---:|---:|---:|---:|
| [02 déc.](https://www.federalreserve.gov/releases/h41/20211202/) | −41 001 | −32 011 | +62 055 | +93 215 |
| [09 déc.](https://www.federalreserve.gov/releases/h41/20211209/) | +11 284 | +14 656 | +50 941 | −10 423 |
| [16 déc.](https://www.federalreserve.gov/releases/h41/20211216/) | +53 447 | +92 207 | −24 375 | +18 035 |
| [23 déc.](https://www.federalreserve.gov/releases/h41/20211223/) | +66 694 | +33 685 | −66 422 | −168 720 |
| [30 déc.](https://www.federalreserve.gov/releases/h41/20211230/) | −149 | −33 339 | −68 813 | −65 054 |

Le [26 novembre](https://www.federalreserve.gov/releases/h41/20211126/) est le point d’amorçage. **10/10** variations des moyennes concordent avec les variations publiées. Pour les soldes de réserve, **2/5** changements inversent leur signe avec l’agrégation ; pour le crédit Fed, **0/5**, mais le 30 décembre, la baisse au point du mercredi est plus de 200 fois celle de la moyenne. La clôture de la CCF change les tableaux 4/6 dans cette même édition ; la série n’est pas à extraire par numéro de ligne.

**Horloge.** En décembre, 16 h 30 New York correspond à 21 h 30 UTC ; premier point horaire suivant 22 h UTC, premier point J+1 à minuit UTC le lendemain de l’édition, avec témoin retardé d’un jour. Ce sont des bornes d’exploitation à partir de l’horaire de diffusion publié, pas des traces de réception. Ne jamais joindre sur le mercredi de référence. Le 26 novembre, à cause de Thanksgiving, la parution datée est vendredi et non jeudi : un horaire hebdomadaire codé en dur avancerait cette édition de 24 h.

**Décision.** Avant un test BTC, enregistrer séparément `table=1, line, basis=weekly_average|wednesday, ref_date, edition_date, known_at`. Comparer les représentations moyenne seule, mercredi seul et signal de désaccord avec les mêmes origines et un témoin âge/calendrier. Deux inversions ne sont ni un score ni une preuve de valeur prédictive. Élargir les éditions archivées avant tout ajustement ; les deux mesures sont issues du même bilan, pas de sources indépendantes.
