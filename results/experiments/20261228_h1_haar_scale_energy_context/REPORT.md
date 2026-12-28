# H+1 — Énergie des échelles de Haar : signal descriptif sans changement de décision

[Protocole préenregistré](PROTOCOL.md) · [Code](check.py) · [Métriques](METRICS.json). 16 SHA d'archives contrôlés, 6 561 fixtures ternaires, 3 172 discordances HIGH sous rotation. Deux sorties JSON octet à octet identiques (SHA-256 `ef0ab8ccd8df9c0014418894a24a064f88ad7b8a8a2fc4e2a8d937759bf4c1bb`). 8 734 origines TRAIN 2018 puis 1 438 + 1 438 DEV, support apparié. Les 18 évaluations sont 9 bras × 2 cohortes, les deux replays de contrôle ne doublent pas le compte.

| Cohorte | Bras | BA % | NLL | Réparations/nuisances vs LAST | Borne inf. Δ vs LAST (pp) | Support TRAIN / inconnu DEV |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 | 0.68857 | 0/0 | 0,000 | 2/0 |
| 2019AugSep | COUNT | 55,443 | 0.68936 | 6/0 | 0,143 | 16/0 |
| 2019AugSep | NET | 55,015 | 0.68886 | 0/0 | 0,000 | 4/0 |
| 2019AugSep | HIGH | 55,015 | 0.68900 | 0/0 | 0,000 | 4/0 |
| 2019AugSep | WIN | 55,015 | 0.68926 | 0/0 | 0,000 | 7/0 |
| 2019AugSep | COARSE | 55,015 | 0.68879 | 0/0 | 0,000 | 4/0 |
| 2019AugSep | JOINT | 55,015 | 0.68903 | 0/0 | 0,000 | 8/0 |
| 2019AugSep | ROT | 55,015 | 0.68860 | 0/0 | 0,000 | 4/0 |
| 2019AugSep | LAG | 55,015 | 0.68842 | 0/0 | 0,000 | 4/0 |
| 2019NovDec | LAST | 56,893 | 0.68372 | 0/0 | 0,000 | 2/0 |
| 2019NovDec | COUNT | 56,754 | 0.68311 | 1/3 | -0,351 | 16/0 |
| 2019NovDec | NET | 56,893 | 0.68085 | 0/0 | 0,000 | 4/0 |
| 2019NovDec | HIGH | 56,893 | 0.68430 | 0/0 | 0,000 | 4/0 |
| 2019NovDec | WIN | 56,893 | 0.68347 | 0/0 | 0,000 | 7/0 |
| 2019NovDec | COARSE | 56,893 | 0.68495 | 0/0 | 0,000 | 4/0 |
| 2019NovDec | JOINT | 56,893 | 0.68553 | 0/0 | 0,000 | 8/0 |
| 2019NovDec | ROT | 56,893 | 0.68362 | 0/0 | 0,000 | 4/0 |
| 2019NovDec | LAG | 56,893 | 0.68374 | 0/0 | 0,000 | 4/0 |

Les codes HIGH diffèrent réellement de ROT (747/685) et LAG (747/652) sur les deux fenêtres ; 957/997 origines ont HIGH=1. Les échelles gagnantes (fine, moyenne, grossière, égalité) : 1 072/304/62/0 puis 1 094/265/79/0. Pourtant HIGH, WIN, COARSE, JOINT, ROT, LAG et NET reproduisent exactement la décision LAST sur les deux fenêtres. COUNT seul répare 6 sans nuisance sur août-septembre (BA 55,443 %, borne +0,143 pp), puis 1 réparation pour 3 nuisances en novembre-décembre. Pas un gain durable ; le signal d'ordre n'est pas activé par ce décodeur. Le contrôle ROT est donc ici une vraie modification de contenu mais pas de décision. La même famille J+1 a déjà échoué au transport récent. Ne pas retuner les seuils sur ce lot.

CUT gelé 55,308 % est seulement descriptif (origines différentes). Pas de 60 % confirmé ; réserve 2022–26 fermée. Aucune conclusion de rentabilité.
