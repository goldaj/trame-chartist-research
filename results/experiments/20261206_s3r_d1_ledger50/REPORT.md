# D1-50 · LEDGER50 : 171 décisions distinctes, aucun gain robuste

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/38a2a099c938e767ce857c5483076806686b5a5f/research/s3r_d1/PROTOCOL_50_LEDGER50_D1.md) · [Code](../../../research/s3r_d1/ledger50.py) · [Synthèse](metrics.json).

L'audit repart des prévisions archivées, pas des meilleurs scores par rapport. Les **43 archives admissibles**, toutes vérifiées, contiennent **336 vecteurs**, dont **179 probabilités** et **171 décisions directionnelles** distinctes sur les mêmes 1 826 origines 2017–21 ; dates, étiquettes et seuils identiques. Les cycles 10/20 sont des audits antérieurs, 21 artificiel, 44/46 diagnostiquent d'autres marques/horizons, et 24 ne conserve pas de fichier par cas. Ils ne sont pas introduits dans la comparaison.

- Maximum brut : **55,37 %**, témoin D1-47 à tranches tournées. Meilleure variante candidate : **55,23 %**, RELIC D1-35. Références : **54,52 %**, TWIN additif ; **53,52 %**, COMPASS.
- Aucun gain simultané et robuste contre les références après rééchantillonnage mensuel et trimestriel et critère de stabilité annuelle. L'enveloppe haute descriptive de cette famille atteint 59,12 % (mois) ou 59,30 % (trimestres) ; ce n'est pas une borne du marché, un test indépendant ni une preuve que 70 % serait impossible.
- Meilleur Brier brut : TIDELOCK, 0,246226 contre 0,247736 pour TWIN, sans qualification simultanée de cette métrique ; elle est descriptive ici.

[Décisions et alias 1](decisions_1.json), [2](decisions_2.json), [3](decisions_3.json), [4](decisions_4.json) · [Brier et alias 1](probabilities_1.json), [2](probabilities_2.json), [3](probabilities_3.json), [4](probabilities_4.json).

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ledger50 --out daily50` sur Python 3.12.16/NumPy CPU. Nécessite les archives privées originales autorisées et leurs agrégats d'empreinte. Chaque agrégat reproduit octet pour octet ; aucun nouveau modèle ajusté, aucune réserve ouverte, aucune prévision par date ni prix publié.
