# D1-112 · MINIMAX

**53,79 %** en donnant plus de poids au groupe du TRAIN le moins bien prédit, contre **54,52 %** pour TWIN, écart −0,73 point (IC apparié mensuel 95 % [−1,85 ; +0,34]). Une année devant TWIN. Les poids appris varient de 20.0 % à 30.7 % selon groupe et pli.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé et reconstruit | 54,52 % | 0,247736 |
| Poids appris depuis l'excès de Brier | 53,79 % | 0,247608 |
| Quatre poids égaux | 54,52 % | 0,247735 |
| Récence fixe croissante | 52,94 % | 0,247210 |

82 décisions changent (4,46 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Les poids égaux et TWIN prennent exactement les mêmes décisions ici, mais leurs probabilités ne sont pas bit à bit égales : les groupes peuvent différer d'une observation. Le Brier légèrement meilleur du candidat ne se convertit pas en gain directionnel. Fixtures groupes égaux, dernier groupe à relation inversée et futur ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ou sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_112_MINIMAX.md) · [Code](../../../research/s3r_d1/minimax.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.minimax --out daily112`. Reconstituer auparavant TWIN D1-38.
