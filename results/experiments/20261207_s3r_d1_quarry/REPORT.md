# D1-103 · QUARRY

**Ne garder que les coefficients de signe stable ne bat pas TWIN.** Sur 1 826 clôtures, 52,49 % contre 54,52 %, soit −2,03 points (IC apparié mensuel 95 % [−4,18 ; +0,38]). Une année devant TWIN, 448 décisions changent (24,48 % de masse équilibrée). Les plus gros coefficients sans test de signe donnent 51,35 %, le dernier tiers du passé donne 52,55 %. Brier du candidat 0,247913 contre 0,247736.

Nombre de coefficients de signe commun par pli : 5, 4, 4, 3, 5 sur 14. La sélection est entièrement ajustée dans le passé. Fixtures régimes opposés, signal constant et mutation future, TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_103_QUARRY.md) · [Code](../../../research/s3r_d1/quarry.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.quarry --out daily103`. Reconstituer auparavant TWIN D1-38.
