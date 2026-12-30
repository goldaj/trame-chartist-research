# Déplacement des rangs prix-volume H+1

**Verdict : non promu.** Le préenregistrement [PROTOCOL.md](PROTOCOL.md) a été publié dans c7cb959b209e74dbff711bbf601105dd4b02fcbd avant calcul. Les 20 scores du parent sont exactement reproduits. 36 évaluations/rejeux, dont 16 nouveaux (8 bras × 2 fenêtres). Deux exécutions CPU, 5,885 et 6,024 s, résultat identique SHA-256 `aa7c6bf6f7ace1bdc43e1ed1948e7169e1a1d26d0455a259a1618807b346fd6f`. 16 archives qualifiées vérifiées par SHA, 6 561 fixtures (4 572/4 788 distances L1/L2 différentes sous rotation), 364 préfixes causaux ; aucune réserve ouverte.

| Fenêtre | Bras | BA % | Plafond double appui % | Répare/dégrade LAST | Borne Δ LAST pp | Borne Δ COUNT pp |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — |
| 2019AugSep | SIGNED | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | ABS | 54,954 | 54,978 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | RANGE | 55,040 | 55,428 | 10/8 | -0,513 | -0,896 |
| 2019AugSep | CHANGE | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | ROT | 54,954 | 55,027 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | ABS-ROT | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | LAG1 | 54,954 | 55,216 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | LAG7 | 54,954 | 56,154 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | L1 | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | L1-ROT | 54,954 | 55,097 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | L2 | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | L2-ROT | 54,954 | 55,344 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | RANGE-L1 | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | RANGE-L1-ROT | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019AugSep | RANGE-L2 | 54,626 | 55,346 | 13/16 | -1,108 | -1,479 |
| 2019AugSep | RANGE-L2-ROT | 54,954 | 54,954 | 0/0 | 0,000 | -0,632 |
| 2019NovDec | LAST | 57,019 | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — |
| 2019NovDec | SIGNED | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | ABS | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | RANGE | 56,244 | 57,019 | 5/15 | -1,298 | -1,363 |
| 2019NovDec | CHANGE | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | ABS-ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | LAG1 | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | LAG7 | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | L1 | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | L1-ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | L2 | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | L2-ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | RANGE-L1 | 57,019 | 57,335 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | RANGE-L1-ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |
| 2019NovDec | RANGE-L2 | 56,297 | 57,019 | 14/23 | -1,425 | -1,437 |
| 2019NovDec | RANGE-L2-ROT | 57,019 | 57,019 | 0/0 | 0,000 | -0,157 |

RANGE-L2 est le seul nouveau bras à modifier les décisions par rapport à LAST : 13 réparations classe 0 et 16 dégradations classe 1 en août–septembre, puis 14 réparations et 23 dégradations en novembre–décembre. Appui double 1329/1335 puis 1322/1335. La rotation appariée reproduit LAST. Les 14 autres scores nouveaux sont exactement LAST ; ce n'est pas une amélioration. RANGE-L1 plafonne à 57,335 % sur la période récente même en connaissant rétrospectivement les réponses (contre 57,019 % réellement). Le meilleur nouveau plafond double appui en première fenêtre vaut 55,346 %. 0/16 bornes positives contre LAST ou COUNT8, 0/16 score ou plafond double appui à 60 %. Ne pas retuner les distances sur ces cohortes.

Les témoins sont locaux, pas les vecteurs exacts CUT. Le plafond ne représente pas un sélecteur causal. Les agrégats de chaque bras et contrôles appariés sont dans [results.json](results.json), le code dans [run.py](run.py). Données prix/volume Bitstamp existantes avec empreintes seulement, sans redistribution brute. Cette étude ne modifie ni bot, ni réserve, ni référence CUT 55,308 %.
