# VALID : le gain de JOINTLETTER vient presque entièrement du volume

[Protocole](PROTOCOL.md) · [Code](check.py) · [Expérience rejouée](../20261207_s3r_exotic_jointletter/REPORT.md). Rejouer depuis une copie préparée de TRAME (cache horaire épinglé, CUT54 et `exotic435/a/metrics.json` de la référence) avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python check.py`. Résultats historiques reproduits à l’identique, seuls les totaux de perte ont été instrumentés.

| Contexte | Signe, bits | Amplitude sachant signe, bits | Volume sachant signe et amplitude, bits | Lettre, bits |
|---|---:|---:|---:|---:|
| Unigramme TRAIN | 0,99960 | 1,01022 | 0,95916 | 2,96898 |
| Prix seul | 0,99245 | 1,01110 | 0,93463 | 2,93818 |
| Prix-volume récents | 0,99478 | 1,01526 | 0,89815 | 2,90820 |
| Prix-volume retardés | 1,00303 | 1,01601 | 0,97093 | 2,98997 |

Sur les **43 056 origines ajustables**, le contexte récent améliore la lettre de **0,06078 bit** par rapport à l’unigramme ; le volume conditionnel s’améliore à lui seul de **0,06101 bit**, le léger gain sur le signe étant compensé par un recul de l’amplitude. Le signe est prédit un peu mieux par le contexte prix seul que par le contexte prix-volume (−0,00233 bit), même si le second prédit mieux les autres attributs. La lettre la plus probable et la somme de probabilités par signe à 0,5 indiquent des côtés différents sur **12 851 origines (29,85 %)** pour le contexte récent. Ce seuil est descriptif : le seuil et la formule de correction dans JOINTLETTER restent inchangés.

Le backtest d’origine reste **55,259 %** en direction contre **55,714 % CUT**. Une grammaire multi-champs doit donc publier la perte du signe et celles des autres attributs séparément, sans promouvoir le meilleur score de lettre seul. Aucun réglage supplémentaire ni réserve ou sortie individuelle publiée.
