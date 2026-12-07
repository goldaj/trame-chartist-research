# H1-273 — CHORDLENS : l'aire signée aide le Brier, pas la direction

Plutôt que les extrema internes, chaque corde de huit heures encode la position temporelle de l'aire signée entre le prix et la corde. Une fixture garde les extrema, les extrémités et l'aire fixes, mais le moment varie.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| CHORDLENS | 55,5683 % | 0,245542 | 1 401 |
| Moment absolu signé par l'aire | 55,5815 % | 0,245546 | 1 359 |
| Moment déphasé | 55,5353 % | 0,245552 | 1 354 |

Écart directionnel −0,146 point vs CUT, IC95 % par mois [−0,317 ; +0,028]. Seulement 20/59 mois devant CUT ; contrôles proches. Brier −0,041 % relatif : les deux témoins améliorent aussi très légèrement les probabilités. Sur 43 800 origines, la masse équilibrée modifiée (3,197 %) est inférieure à l'écart de CUT à 60 %. Rien ne justifie de promouvoir le token.

Contrôles de l'échelle, du futur, du trou et des labels ; double calcul CPU à l'identique, 2017–21 uniquement. Protocole `bdabdba19997a8aa23258b835e66debad926dc0c`. Code `research/s3r_exotic/chordlens_h1_273.py`, commande `python -m research.s3r_exotic.chordlens_h1_273 --out exotic273`. [Métriques](metrics.json).
