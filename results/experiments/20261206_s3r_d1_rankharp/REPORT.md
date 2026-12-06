# D1-92 · RANKHARP

**Les rangs empiriques, avec ou sans champs de queue, restent sous TWIN.** Sur 1 826 clôtures, 53,98 % contre 54,52 %, soit −0,54 point (IC apparié mensuel 95 % [−1,82 ; +0,69]). Aucune année devant TWIN, 150 décisions changent. Les 14 rangs seuls donnent 54,00 %, et le témoin affine borné 53,82 %. Le Brier du candidat est 0,247690 contre 0,247736 pour TWIN, témoin affine à 0,247434.

Les 42 colonnes ont un rang effectif entre 39 et 39 sur les plis TRAIN, notamment à cause des champs discrets et des égalités. Fixtures : rang moyen des valeurs répétées, ordre invariant par transformation croissante et futur n'altérant pas l'encodage du passé. TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_92_RANKHARP.md) · [Code](../../../research/s3r_d1/rankharp.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.rankharp --out daily92`. Reconstituer auparavant TWIN D1-38.
