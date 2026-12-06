# D1-20 · LEDGER-PLUS

**Aucun progrès confirmé contre COMPASS-D1 ni TWIN additif sur le panel exploratoire.** Dix-huit archives D1-01–19 (hors D1-10, audit sans nouvelles prévisions) sur les mêmes 1 826 clôtures 2017–21 : 132 vecteurs, 75 distributions distinctes et 68 suites de directions distinctes. Pas de rejet, d'ajustement, ni d'accès aux réserves 2022–26.

| Repère | Précision équilibrée |
|---|---:|
| COMPASS-D1 | 53,52 % |
| TWIN additif | 54,52 % |
| Maximum brut : net et part de grands symboles (KNOTDAY, sans pile) | 54,56 % |

Le maximum est à **+1,04 point** de COMPASS-D1 et **+0,04 point** de TWIN. Rayons des différences simultanées : **3,08 / 3,38 points** face à COMPASS-D1 (mois/trimestres); **3,21 / 3,17 points** face à TWIN. Aucune variante ne satisfait les deux bornes et quatre années en faveur d’un gain, quelle que soit l’ancre. L’enveloppe supérieure descriptive des méthodes déjà essayées est de **57,91 %** par mois et **57,83 %** par trimestre, pas un plafond pour des grammaires futures. Le meilleur Brier reste descriptivement CONTEXT (0,247432), qui n’a pas le meilleur score de direction. 70 % non atteint.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_20_LEDGER_PLUS.md) : `deeaf8af4c3530933f56d57f0cad79344f2374b9`. Dates, labels et seuils identiques entre archives ; empreintes vérifiées. Deux exécutions CPU monothread : mêmes agrégats JSON. [Agrégats, alias et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ledger_plus --root . --out daily20`. Aucun prix ou cas unitaire publié.

**Suite** : vérifier sur un monde nul l’optimisme créé par un dictionnaire trop fin, avant d’essayer un vocabulaire plus riche avec apprentissage strictement TRAIN, fréquences lissées et repli pour les symboles rares. Ne pas sélectionner sur cet audit.
