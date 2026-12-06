# D1-97 · CARDINAL

**Les cartes prix–volume conjointes ne battent pas TWIN.** Sur 1 826 clôtures, 54,47 % contre 54,52 %, soit −0,05 point (IC apparié mensuel 95 % [−1,25 ; +1,14]). Deux années devant TWIN, 96 décisions changent. La carte construite à partir des marginales seules atteint 53,55 %, les volumes tournés atteignent 53,84 %. L'écart de +0,92 point contre les marginales ne passe pas le seuil corrigé. Brier du candidat 0,247806 contre 0,247736.

Les cartes conservent les positions relatives de prix et de volume, pas le niveau absolu ni l'identité des heures. Fixtures de marginales égales avec associations différentes, prix plat, unités et futur ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_97_CARDINAL.md) · [Code](../../../research/s3r_d1/cardinal.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.cardinal --out daily97`. Reconstituer auparavant TWIN D1-38.
