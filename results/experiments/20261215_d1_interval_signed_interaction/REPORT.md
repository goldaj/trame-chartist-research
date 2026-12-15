# D1 : coder l’orientation des intervalles ne confirme pas le gain de 2020

On garde le même décodeur et le même nombre de champs. Seul le dernier caractère relationnel cède sa place à une interaction signée des deux couples, décrivant l’ordre du déplacement et de l’élargissement. Les témoins utilisent l’intensité sans signe ou l’accord entre couples. Le déterminant est non nul dans 174 / 159 / 136 jours en 2019 / 2020 / 2021.

| Année | TWIN | Grammaire d’origine | Interaction orientée | Intensité seule | Accord |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 53,02 % | 51,62 % | 49,68 % | 52,23 % |
| 2020 | 56,65 % | 60,095 % | 57,77 % | 57,94 % | 57,53 % |
| 2021 | 55,70 % | 54,08 % | 54,31 % | 53,50 % | 53,21 % |

L’orientation perd **2,32 points** par rapport à la grammaire d’origine en 2020, IC apparié mensuel [−4,12 ; −0,38]. Elle change 12 décisions, dont sept lors d’une interaction non nulle. Même les jours où l’interaction vaut zéro peuvent changer, car le dernier champ diffère et les coefficients sont réajustés sur TRAIN. En 2021 elle gagne +0,23 point contre la grammaire d’origine, mais reste sous TWIN et l’IC du gain (−2,20 à +2,89 points) ne tranche pas. La capacité démontrée dans les [fixtures d’ordre](../20261215_gram_interval_signed_order_interaction/REPORT.md) ne se transforme pas ici en signal directionnel robuste. Ce test n’isole pas la valeur absolue de la largeur connue et celle de l’interaction à la fois : il mesure le remplacement à capacité constante.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json), avec hashes des champs, cohortes et coefficients. Rejouer depuis le même dossier des entrées D1 gelées via `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Pas d’ajustement des seuils ni de réserve ouverte, ni de prix/sorties individuels.
