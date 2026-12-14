# H1 · Le premier passage des signes se code, mais ne relève pas CUT

Protocole préalable 5babded3573be8a46353ddaf0b4fdcdba2769c7f. 17 509 TRAIN, 26 268 fenêtres sur 26 279 heures MONITOR. Toutes les étiquettes encodées étaient closes strictement avant l’origine. Sur 15 890 passages initiaux, le signe correspond à la somme finale dans 13 425 cas, est opposé dans 360 et la somme est nulle dans 2 105.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,964 % | — |
| Somme seule | 55,953 % | 23 / 26 |
| Somme et extrêmes | 55,759 % | 379 / 416 |
| Plus rang et signe du premier passage | 55,697 % | 412 / 465 |
| Plus rang et signe, ordre permuté | 55,720 % | 437 / 483 |

Le vrai ordre ne bat pas le témoin permuté. Son écart avec CUT est de −0,268 point, quantiles 5–95 % en blocs mensuels [−0,444 ; −0,103]. Le codage contient bien une information que la somme ne restitue pas, sans que cela rende la direction prochaine plus prévisible dans ce modèle. Réserve fermée.
