# H1-193 · MINIMAX-H1

**55,583 %** pour les poids appris sur les périodes TRAIN les plus difficiles, contre **55,714 %** pour CUT ; écart −0,131 point (IC apparié mensuel 95 % [−0,217 ; −0,049]), une année devant CUT. Poids égaux : mêmes directions que CUT, probabilités légèrement différentes. Récence : 55,588 %. Brier du candidat 0,245636 contre 0,245642 pour CUT ; ce petit écart ne se convertit pas en gain directionnel.

Poids de groupe appris entre 16.8 et 32.6 % ; 395 décisions modifiées (0,90 % de masse équilibrée), trop peu pour combler 4,286 points sur cette cohorte, même toutes corrigées. Les poids sont recalculés uniquement dans chaque TRAIN. Fixtures groupes égaux, lien inversé et futur ; CUT reconstruit et replay bit à bit. Aucun gain promu, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_193_MINIMAX.md) · [Code](../../../research/s3r_exotic/minimax.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.minimax --manifest input-manifest.json --out exotic193`. Reconstituer auparavant CUT H1-54.
