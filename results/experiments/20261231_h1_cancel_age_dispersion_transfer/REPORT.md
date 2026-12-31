# Dispersion des âges annulés · transfert H+1

[Préenregistrement code et protocole](https://github.com/goldaj/trame-chartist-research/commit/f741ae00c231030aa04a7004f8dbbb3f324d4183). 20 évaluations/rejeux, 8/8 témoins exacts du pilote H1 précédent, 12 autres. 16 SHA, 6 561 mots synthétiques, 364 préfixes, deux reprises identiques (1,786/1,682 s, SHA256 f8201dc16d66c29d62ca9f4406c39203c0187e7b974989dfabc5a04ee6dd6a33). Réserve fermée.

| Bras | Août–sept. 2019 BA | Novembre–déc. 2019 BA | Borne vs LAST (pp) | Borne vs COUNT8 (pp) |
|---|---:|---:|---:|---:|
| LAST | 54.954 | 57.019 | — | — |
| COUNT8 | 55.268 | 57.022 | — | — |
| SIGNED | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| ABS | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| VAR-LIFO | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| VAR-FIFO | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| MEAN-LIFO | 55.219 | 56.935 | -0.090 / -0.395 | -0.566 / -0.461 |
| MEAN-FIFO | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| VAR-DIFF | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |
| ROT-VAR-DIFF | 54.954 | 57.019 | 0.000 / 0.000 | -0.632 / -0.157 |

La fixture reproduit exactement 530/1106 seconds moments différents parmi mots soldés, malgré moyenne égale. Dans le marché H1, **10/12 bras-fenêtres exactement LAST**. Les deux variances, différence et rotation n'apportent aucune décision corrigée sur les 2 670 heures. MEAN-LIFO seule modifie 10 puis7 décisions (7R cl0/3D cl1 puis3R cl0/4D cl1) ; BA55,219 puis56,935, bornes −0,090/−0,395 face LAST, −0,566/−0,461 face COUNT8. Les plafonds à double support restent au plus57,072. Même les 947 codes VAR-LIFO distincts du témoin SIGNED dans la période récente ne changent aucune décision. 0/12 borne positive LAST ou COUNT8, 0 BA≥60. Pas de transfert du résultat descriptif J1 ; pas de promotion. CUT gelé55,308% descriptif seulement. Le résultat motive d'abandonner la comparaison de moments sur ces fenêtres plutôt que multiplier les seuils.
