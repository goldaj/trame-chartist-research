# H+1 — méta-grammaire médiane/corde conditionnelle

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/87fa03681e12ccaf2bbbb95866bac444ad4dbef1/results/experiments/20261228_h1_median_chord_conditional_switch/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

22 évaluations, 16 SHA natifs, 8 740 TRAIN et deux DEV de 1 444 origines. 18 026 fixtures, 723 478 contrôles et 2 161 durées de frontières retardées exactes. La règle conditionnelle reste celle de J1, choisie avec le token précédent et verrouillée jusqu'à fermeture. Les 324 symboles nominaux des bras complets ont exactement les mêmes champs, quel que soit le choix d'horloge.

| Bras | Août–sept. BA | Nov.–déc. BA | Bascules vs LAST | Bonnes réponses nettes |
|---|---:|---:|---:|---:|
| LAST | 55,058 % | 56,932 % | 0/0 | 0/0 |
| MODE | 55,058 % | 56,932 % | 0/0 | 0/0 |
| LENGTH | 55,058 % | 56,932 % | 0/0 | 0/0 |
| ROUTE | 53,993 % | 56,541 % | 94/112 | -16/-6 |
| INVERSE | 53,634 % | 56,483 % | 113/111 | -21/-7 |
| ALT | 53,875 % | 55,290 % | 132/130 | -20/-24 |
| ALWAYS-MED | 54,267 % | 56,040 % | 43/45 | -11/-13 |
| ALWAYS-AREA | 54,535 % | 56,290 % | 61/113 | -7/-9 |
| FIX4 | 55,058 % | 56,932 % | 0/0 | 0/0 |
| CLOCK-LAG | 54,278 % | 54,267 % | 153/165 | -13/-39 |
| TOKEN-LAG | 54,686 % | 56,731 % | 58/75 | -6/-3 |

ROUTE ferme 267/260 fois (182/163 strictes) ; mode AREA choisi sur 504/530 origines incluant les tokens ouverts. Les sorties ROUTE diffèrent INVERSE sur 1 205/1 248, ALT sur 960/1 134, MED permanent sur 1 216/1 223, AREA permanent 1 024/1 201. Le contrôle aux durées décalées CLOCK diffère sur 1 004/1 045, mais ROUTE n'améliore pas LAST : −16/−6 bonnes réponses nettes, bornes −2,105/−1,658 points. L'avantage local vs CLOCK au second lot (+0,893 point de borne) ne suffit pas face aux autres témoins. MODE et LENGTH, ainsi que FIX4, reproduisent exactement LAST sur les deux lots. La très forte variation du découpage ne se traduit pas en décision utile.

Pas de transport du gain J1 2018 de l'ablation MODE ; pas de retune. `python run.py Q1Q2 Q3 Q4 mois2019`. Cible commune, sources bornées et gelées, aucun prix, signal individuel ni poids publié. Aucune réserve ni promotion.
