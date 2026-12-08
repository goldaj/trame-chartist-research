# H1-487 TARGETSEAM — passer du signe du corps à la direction officielle
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/targetseam_h1.py) · [Agrégats](metrics.json)

Sur les 43 800 origines, **1 462 (3,34 %)** changent de label binaire quand on passe de clôture→clôture à ouverture→clôture, contre [0,27 % à J+1](../20261208_s3r_d1_targetseam/REPORT.md). Les cibles officielles ont été reconstruites identiquement pour toutes les heures.

La lecture de [H1-486](../20261208_s3r_exotic_surfacetype/REPORT.md) a été rejouée à l'identique sur ses 42 384 heures ajustables. Les mêmes prédictions du signe du corps sont ensuite comparées à la cible officielle, sans réentraîner :

| Lecture | Exactitude brute sur le corps (3 états) | Exactitude brute sur la direction officielle | Exactitude équilibrée sur la direction officielle |
|---|---:|---:|---:|
| État de série | 53,64 % | 53,84 % | 53,55 % |
| Classe majoritaire | 51,33 % | 51,28 % | 50,00 % |

Le signe auxiliaire capte donc quelque chose qui se retrouve sur la cible officielle, sans établir d'amélioration de CUT. Le chiffre de 53,55 % est celui du prédicteur auxiliaire testé seul, sur son masque, pas celui de l'assemblage Ridge publié dans H1-486. Aucun ajustement de CUT, aucune ouverture de la réserve 2022–26.

Rejouer `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/targetseam_h1.py` après H1-486. Deux reproductions identiques ; SHA-256 `ce0fbf5435505910abef1db85472260780e58128776f8b315576a944298b95ef`. Aucun prix ou label unitaire publié.
