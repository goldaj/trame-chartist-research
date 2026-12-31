# H+1 · Mélanges d'amplitude à poids fixe et causal : gain sur fréquence mais pas sur contexte

Préenregistré à `4eb68b68ef7fc9de1d409279a72c05a764755d83`, même mécanisme que J+1, sans retuner le taux. 16 scores, 8/8 parents exacts, 8 nouveaux, 16 SHA, 364 préfixes, 16 tests de troncature et de réponse actuelle, deux exécutions identiques 3,490/2,790 s, SHA256 `2cb59789a67b5acb8839ff1bc00fb3b6b3476f38df73537118809e3994864e47`.

| Fenêtre | Bras | Brier | Logloss | Amplitude exacte % | Token conjoint % | Borne gain Brier / FREQ | Borne / CTX | Borne / MIX |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | FREQ-DECAY720 | 0.162137 | 1.486619 | 29.813 | 17.154 | — | — | — |
| 2019AugSep | CTX-DECAY720 | 0.159250 | 1.477441 | 30.637 | 17.004 | 0.000871 | — | — |
| 2019AugSep | MIX-DECAY720 | 0.159728 | 1.476403 | 30.637 | 16.779 | 0.001293 | -0.001470 | — |
| 2019AugSep | HEDGE-DECAY720 | 0.159367 | 1.476583 | 31.386 | 17.079 | 0.000910 | -0.000488 | -0.000495 |
| 2019AugSep | FREQ-DECAY2160 | 0.163521 | 1.498402 | 28.015 | 14.532 | — | — | — |
| 2019AugSep | CTX-DECAY2160 | 0.160927 | 1.484034 | 30.187 | 16.330 | -0.000603 | — | — |
| 2019AugSep | MIX-DECAY2160 | 0.159839 | 1.481130 | 28.689 | 14.532 | 0.002011 | -0.000590 | — |
| 2019AugSep | HEDGE-DECAY2160 | 0.160587 | 1.483445 | 27.715 | 14.532 | 0.000473 | -0.001198 | -0.002013 |
| 2019NovDec | FREQ-DECAY720 | 0.159073 | 1.458055 | 31.086 | 17.603 | — | — | — |
| 2019NovDec | CTX-DECAY720 | 0.155226 | 1.441516 | 28.914 | 16.330 | 0.001553 | — | — |
| 2019NovDec | MIX-DECAY720 | 0.156034 | 1.443687 | 30.936 | 17.378 | 0.001802 | -0.001955 | — |
| 2019NovDec | HEDGE-DECAY720 | 0.155427 | 1.442468 | 29.064 | 16.479 | 0.001479 | -0.000525 | -0.000408 |
| 2019NovDec | FREQ-DECAY2160 | 0.159267 | 1.463506 | 31.835 | 17.079 | — | — | — |
| 2019NovDec | CTX-DECAY2160 | 0.156080 | 1.444177 | 30.037 | 16.629 | -0.000024 | — | — |
| 2019NovDec | MIX-DECAY2160 | 0.155278 | 1.444425 | 31.685 | 17.603 | 0.002312 | -0.000777 | — |
| 2019NovDec | HEDGE-DECAY2160 | 0.155928 | 1.444773 | 30.112 | 17.079 | 0.000345 | -0.000201 | -0.002072 |

**8/8 mélanges** améliorent FREQ en borne Brier, dont les quatre HEDGE. Mais **0/8** battent CTX en borne, et **0/4 HEDGE** battent le mélange moitié-moitié en borne. Les deux parents CTX720 battent déjà FREQ. En novembre–décembre N2160, MIX .155278 vs FREQ .159267 (−2,50%, borne +.002312) et CTX .156080 (borne −.000777), HEDGE .155928. Exact conjoint MIX17,603 % vs FREQ17,079 et CTX16,629 (descriptif, pas de borne sur ce critère). À N720 MIX17,378 % < FREQ17,603, > CTX16,330. Les probabilités peuvent être améliorées sans rendre le premier choix plus fiable. L'effet de mélange ne prouve pas l'importance de la mise à jour des poids ; un témoin fixe est aussi bon en borne. Direction LAST inchangée, pas de 60 % confirmé ni sélection sur réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
