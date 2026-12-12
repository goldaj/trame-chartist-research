# J+1 — Plus de signes fiables à l'arrondi ne donne pas une meilleure direction

[Protocole](PROTOCOL.md) b7cf254. Même famille de [rejeu nominal/réel](../20261212_d1_real_nominal_separation/REPORT.md), avec `grammar_check.py` de la [fixture](../20261212_gram_treasury_telescope_token/check.py) et le présent `check.py`. Précontrôle UTC réussi ; le parseur convertit les nombres NumPy en entiers Python avant la fixture de signe. 696 jours / 479 éditions TRAIN, 712 / 488 MONITOR. Avec le tampon supplémentaire, les 712 jours ne sont pas la même cohorte que ceux du précédent test ; comparer seulement les bras de ce tableau.

| Bras | BA appariée | BA avec repli |
|---|---:|---:|
| TWIN | 56,233 % | 54,521 % |
| Signe brut | 55,458 % | 54,241 % |
| Témoin ±4 pb | 56,741 % | 54,724 % |
| Deux signes locaux seuls | 55,449 % | 54,224 % |
| Primaire ±2 pb | 55,419 % | 54,216 % |
| Âge/calendrier | 53,911 % | 53,639 % |
| Primaire retardé | 55,244 % | 54,122 % |

Le primaire répare 34 décisions et en dégrade 39 : −0,813 pp, intervalle descriptif [−3,265 ; +1,581]. Le témoin ±4 pb répare 52 décisions et en dégrade 48, +0,509 pp [−2,501 ; +3,434]. Ce témoin n'est donc pas promu ; ne pas optimiser le seuil sur ces mêmes données. Le surcroît de couverture obtenu mathématiquement face à l'arrondi n'est pas une source de compétence directionnelle validée. Réserve fermée.
