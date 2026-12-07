# D1-150 CORRECTIONAUDIT

**Parmi 142 suites de décisions distinctes, 23 changent assez de décisions pour atteindre 70 % sur le papier. Une seule touche effectivement assez d'erreurs de TWIN : la prévision constante**, qui abîme trop de réponses justes et obtient 50 %. Aucun modèle testé n'atteint 70 % et **aucun gain robuste** de direction ou de Brier n'apparaît après correction simultanée. Il ne s'agit pas d'une borne générale sur la prévisibilité du BTC, seulement du potentiel des modifications déjà produites sur cette cohorte.

48 archives compatibles parmi les cycles 101–149, 280 vecteurs (témoins compris), 149 probabilités distinctes. D1-132 FORKTEST n'a pas d'archive de décisions de modèle, il est exclu. Seuil et références TWIN-38 inchangés, 1 826 clôtures cibles 2017–21. Pour comparer équitablement les hausses et les non-hausses, les masses de correction et de dégradation utilisent des poids équilibrés par classe. Sur 26 profils qui modifient au moins 15 % des décisions pondérées, un seul améliore TWIN d'un montant strictement positif ; médiane de 46,7 % des changements corrigés.

Le meilleur score brut de l'audit est **54,90 %**, [AFTERRELEASE](../20261207_s3r_d1_afterrelease/REPORT.md), avec 1,27 point de bonnes corrections face à 0,89 point de réponses devenues fausses, soit +0,381 point net. Borne simultanée négative et trois années favorables sur cinq. [ELASTIC](../20261207_s3r_d1_elastic/REPORT.md) suit à 54,84 % et passe quatre années, mais ne franchit pas la borne. Les scores et témoins ne sont pas indépendants ; aucune sélection pour une nouvelle validation n'a été effectuée. Cet audit ne rejuge pas les cycles 01–99 examinés par [CENTURY](../20261206_s3r_d1_century/REPORT.md).

Fixtures de déduplication et d'équilibrage ; deux exécutions, métriques identiques ; aucun vecteur individuel publié ni ouverture de réserve 2022–26.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_150_CORRECTIONAUDIT.md) · [Code](/research/s3r_d1/correctionaudit_d1_150.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.correctionaudit_d1_150 --out daily150
```
