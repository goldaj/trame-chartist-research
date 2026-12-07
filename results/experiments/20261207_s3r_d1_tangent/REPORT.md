# D1-104 · TANGENT

**La pente médiane robuste ne bat pas TWIN ou la droite ordinaire.** Sur 1 826 clôtures, 54,15 % contre 54,52 %, soit −0,37 point (IC apparié mensuel 95 % [−2,31 ; +1,46]). Une année devant TWIN, 286 décisions changent. La droite ordinaire atteint 54,66 % (avantage descriptif de +0,14 point sur TWIN non testé comme contraste primaire) ; les retours tournés donnent 53,97 %. Brier du candidat 0,247205 contre 0,247736 pour TWIN, le témoin linéaire est à 0,247124.

La pente médiane résiste à une pointe isolée dans la fixture. La normalisation est relative à la variation du chemin clos, et les fixtures testent aussi unités, prix plat et avenir. TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_104_TANGENT.md) · [Code](../../../research/s3r_d1/tangent.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.tangent --out daily104`. Reconstituer auparavant TWIN D1-38.
