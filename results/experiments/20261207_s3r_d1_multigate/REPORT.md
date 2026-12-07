# D1-263 MULTIGATE — les variantes existantes ne suffisent pas à 70 %

[Protocole](../../../research/s3r_d1/PROTOCOL_263_MULTIGATE.md) · [Code](../../../research/token_grammar/multigate_d1.py) · [Mesures](metrics.json)

Audit de TWIN et cinq prédictions déjà gelées : TRISCOPE concat et interactions, WICKCHOIR, SWITCHBACK, FIRSTPEAK. 1 826 dates, labels, seuils et vecteur TWIN identiques, deux relectures identiques. Au moins une variante s'écarte de TWIN sur 477 jours (26,1 %). Parmi eux, 220 jours sont des erreurs TWIN réversibles par au moins une variante (134 hausses, 86 baisses).

Même en connaissant chaque réponse à l'avance, choisir au mieux entre les six prédictions ne donne que **66,437 %** contre **54,521 %** pour TWIN. C'est une borne propre à ces sorties sur cette cohorte, pas un score atteignable en pratique et pas une borne pour toutes les grammaires multi-échelles. La règle sans fit qui inverse TWIN en cas d'accord des cinq variantes opposées change 20 décisions et atteint **54,639 %** brut, sans validation indépendante.

| Année | Jours | Désaccords | TWIN | Oracle non causal |
|---|---:|---:|---:|---:|
| 2017 | 365 | 114 | 55,507 % | 70,865 % |
| 2018 | 365 | 103 | 49,917 % | 61,952 % |
| 2019 | 365 | 119 | 52,500 % | 67,658 % |
| 2020 | 366 | 83 | 56,652 % | 67,309 % |
| 2021 | 365 | 58 | 55,698 % | 62,236 % |

Ne pas ajuster un éliseur sur ces cinq sorties pour viser 70 % : aucune manière de choisir entre elles n'y arrive sur cette cohorte. Poursuivre les mécanismes ou sources susceptibles de corriger d'autres jours. Aucune réserve ni fit.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.multigate_d1 --out out/d1-263`.
