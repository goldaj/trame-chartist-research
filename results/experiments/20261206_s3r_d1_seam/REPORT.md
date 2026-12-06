# D1-95 · SEAM

**Isoler la première heure UTC ne bat pas TWIN en direction D1.** Sur 1 826 clôtures, 54,36 % contre 54,52 %, soit −0,16 point (IC apparié mensuel 95 % [−0,50 ; +0,17]). Deux années devant TWIN, 11 décisions changent. La deuxième heure donne 54,38 %, et l'heure de 12 h à 13 h UTC 54,64 %, écart descriptif non robuste. Brier du candidat 0,247739 contre 0,247736 pour TWIN.

La couture de minuit est un repère de l'horloge, non une interruption des transactions. La fixture montre deux jours de même retour et amplitude totale avec mouvement opposé dans la première heure. Fixtures d'échelle et mutation future, TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_95_SEAM.md) · [Code](../../../research/s3r_d1/seam.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.seam --out daily95`. Reconstituer auparavant TWIN D1-38.
