# H1-340 MULTIGATE — choisir entre les variantes ne suffit pas à 60 %

[Protocole](../../../research/s3r_exotic/PROTOCOL_340_MULTIGATE.md) · [Code](../../../research/token_grammar/multigate_h1.py) · [Mesures](metrics.json)

Audit de CUT et des cinq sorties déjà gelées : TRISCOPE concat et interactions, WICKCHOIR, SWITCHBACK et FIRSTPEAK. 43 800 origines, labels, seuils et vecteur CUT identiques. Deux relectures identiques. Au moins un mot diffère sur 3 217 origines (7,34 %). 1 562 erreurs CUT réparables par une variante (719 hausses et 843 baisses).

Même en ayant les réponses, choisir parmi ces six sorties plafonne à **59,291 %** sur cette cohorte, contre **55,714 % CUT**. Ce n'est pas une performance réelle ni une limite pour de nouveaux modèles. La règle sans fit, cinq variantes opposées et unanimes, change 256 décisions mais fait **55,691 %**. Ne pas entraîner un arbitrage sur ces cinq sorties pour viser 60 % ; il faut de nouvelles décisions au-delà de celles-ci. Aucune réserve ni fit.

| Année | Heures | Désaccords | CUT | Oracle non causal |
|---|---:|---:|---:|---:|
| 2017 | 8760 | 813 | 53,633 % | 58,329 % |
| 2018 | 8760 | 786 | 57,288 % | 61,745 % |
| 2019 | 8760 | 635 | 57,282 % | 60,877 % |
| 2020 | 8760 | 541 | 56,830 % | 59,716 % |
| 2021 | 8760 | 442 | 53,807 % | 56,034 % |

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.multigate_h1 --out out/h1-340`.
