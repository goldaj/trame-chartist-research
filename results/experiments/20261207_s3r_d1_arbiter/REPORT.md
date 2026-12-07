# D1-115 · ARBITER-D1

**53,58 %** pour l'arbitre entraîné sur les anciens désaccords, contre **54,52 %** pour TWIN, écart −0,94 point (IC apparié mensuel 95 % [−2,19 ; +0,36]). Une seule année devant TWIN, pas de gain. Sans nombre de voix on obtient 53,70 %, et avec les anciennes erreurs réappariées 53,67 %. Brier du candidat 0,247784, contre 0,247736 pour TWIN.

L'arbitre change 158 décisions : 70 sont corrigées, 88 détériorées. La masse équilibrée de décisions changées est 8,60 %, trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Le [77 % théorique de D1-114](../20261207_s3r_d1_union/REPORT.md) suppose la connaissance des réponses, que l'arbitre n'a pas. Il se replie sur TWIN en 2017 ; le TRAIN n'a que 186, 348, 538 puis 709 cas disputés dans les années suivantes.

Seuil et référence TWIN inchangés, labels des plis de score jamais utilisés pour leur propre sélection. Tests de mutation du score et cellule trop petite, empreintes et replay bit à bit. Aucun gain promu, aucune réserve ouverte, aucun détail individuel publié.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_115_ARBITER.md) · [Code](../../../research/s3r_d1/arbiter.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.arbiter --out daily115`. Reconstituer auparavant les archives D1-38, 96, 103 et 108.
