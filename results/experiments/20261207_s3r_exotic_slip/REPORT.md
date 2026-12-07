# H1-179 · SLIP-H1

**55,684 %** de précision équilibrée contre **55,714 %** pour CUT ; écart −0,030 point, IC 95 % apparié mensuel [−0,135 ; +0,067] point. Deux plis annuels sur cinq favorisent SLIP face à CUT. L'ordre des deux impulsions ne bat pas non plus le témoin réapparié.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| SLIP : ordre relatif | 55,684 % | 0,245629 |
| Rapport symétrique | 55,631 % | 0,245636 |
| Premières impulsions réappariées | 55,708 % | 0,245651 |
| Contexte horaire seul | 55,011 % | 0,246913 |

**457 décisions** sur 43 800 changent face à CUT (1,045 % de masse équilibrée), trop peu pour combler les 4,286 points jusqu'à 60 % sur cette cohorte, même si elles s'amélioraient toutes. Les quatre nouveaux champs ont rang quatre sur le TRAIN initial. Les fixtures d'ordre, de collision, d'échelle, de prix constants et de mutation future passent. CUT et replay bit à bit. Aucun score confirmatoire, aucune période réservée ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_179_SLIP.md) · [Code](../../../research/s3r_exotic/slip.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.slip --manifest input-manifest.json --out exotic179`. Reconstituer auparavant CUT H1-54.
