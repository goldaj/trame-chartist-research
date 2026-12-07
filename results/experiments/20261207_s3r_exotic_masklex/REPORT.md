# H1-183 · MASKLEX

**55,426 %** de précision équilibrée contre **55,714 %** pour CUT ; écart −0,289 point (IC apparié mensuel 95 % [−0,541 ; −0,052] point). Une année devant CUT. Le mot masqué ne bat pas le mot exact ni l'histogramme sans ordre en résultat ponctuel.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé | 55,714 % | 0,245642 |
| Lexique avec lettre ignorée | 55,426 % | 0,245705 |
| Mot exact | 55,450 % | 0,245751 |
| Histogramme | 55,601 % | 0,245786 |

2 077 décisions changées (4,74 % de masse équilibrée), assez en principe pour couvrir les 4,286 points jusqu'à 60 % sur cette cohorte, mais avec un effet mesuré négatif. Nombre médian de correspondances non lissées par pli (regroupant les huit masques) : 256, 335, 409, 481, 539. Les fixtures distinguent même histogramme et mot différent, lettre ignorée et classe sans voisin ; le TRAIN est invariant à la mutation des labels de score. Cohorte de référence reconstruite exactement, probabilités de CUT relues dans son archive épinglée, replay bit à bit. Aucun score confirmatoire, réserve ouverte ou détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_183_MASKLEX.md) · [Code](../../../research/s3r_exotic/masklex.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.masklex --out exotic183`. Reconstituer auparavant CUT H1-54.
