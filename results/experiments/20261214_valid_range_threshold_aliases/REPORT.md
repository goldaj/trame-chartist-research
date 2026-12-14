# VALID — Le mot offre de nouvelles coupures, la tête n’en a pas profité

Sur le masque causal de séjour terminal d’au moins six heures, la longueur signée permet **18 coupures en 2016** et **19 en 2021**. Le dernier signe seul n’en permet qu’une dans chaque cas, toujours incluse dans celles de la longueur. On compte une coupure et son complément comme une seule, sans les constantes.

| Cohorte | Origines | Coupures du mot | Dernier signe | Occupation nette | Mot et occupation en commun |
|---|---:|---:|---:|---:|---:|
| 2016 toutes | 363 | 23 | 2 | 24 | 2 |
| 2016 masquées | 122 | 18 | 1 | 20 | 3 |
| 2021 toutes | 362 | 24 | 2 | 24 | 2 |
| 2021 masquées | 130 | 19 | 1 | 22 | 4 |

La [tête ajustée](../20261214_d1_prior_range_supported_fallback/REPORT.md) prenait des décisions identiques avec le mot et le signe sur le dernier de ces supports. Ce n’est donc **pas** un alias de représentation : la tête choisit une coupure commune sans démontrer que les autres sont utiles. Ce contrôle n’utilise aucun label ; il ne valide ni une autre coupure ni une meilleure tête. Envisager un candidat fixé exclusivement en TRAIN avec seuil préspécifié seulement si le support est suffisant, sans optimisation a posteriori sur ce test.

Gel `3b822f01a8e0b5d51b6242e511b0c501341f3a4d`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy ; seul (t) est consulté dans le gel).
