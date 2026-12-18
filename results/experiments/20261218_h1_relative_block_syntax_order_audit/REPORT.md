# Audit H+1 : contrôle sans ordre et égalités

Le contrôle initial gardait l'ordre relatif des blocs de même rendement net quand leurs autres champs différaient. Le nouveau contrôle trie sur les trois champs. [Audit gelé](PROTOCOL.md) avant calcul au commit `07a160b63ad530adb0557eef8eac95854d6b9011` ; l'expérience d'origine reste intacte.

| Cohorte | Origines | Susceptibles à la permutation | Triples effectivement modifiés |
|---|---:|---:|---:|
| TRAIN 2017–19 | 26 277 | 62 | 32 |
| MONITOR 2020 | 8 760 | 0 | 0 |
| MONITOR 2021 | 8 760 | 0 | 0 |

Les 17 520 labels concordent toujours avec les clôtures indépendamment relues. La correction touche des lignes d'entraînement, d'où les quelques décisions différentes lors du test malgré les mêmes champs sur les dates de MONITOR.

| Bras | Avant | Tri canonique | Décisions changées |
|---|---:|---:|---:|
| CUT | 55,308 % | 55,308 % | 0 |
| Sac sans ordre | 54,970 % | 54,993 % | 16 |
| Ordonné | 54,733 % | 54,744 % | 12 |
| Inversé | 54,733 % | 54,744 % | 12 |
| Permuté par origine | 55,093 % | 55,041 % | 29 |

Ordonné : 702 réparations, 774 dégradations ; borne inf. bootstrap 95 % du gain contre CUT : −0,923 point. **Aucune promotion** : l'ordre réel reste derrière le sac corrigé, le témoin permuté et CUT. L'audit ne révèle pas une utilisation des réponses futures.

**Limite de représentation.** Sur cinq blocs synthétiques à rendements positifs distincts, tous à impulsion initiale, les 120 permutations n'engendrent que 16 codes par signes ; une même classe en compte jusqu'à 16. L'étude exclut un gain pour ces champs, pas pour tout codage complet de l'ordre. Cette limite est démontrée sur le cas synthétique, pas déclarée fréquente dans les marchés.

Deux exécutions donnent le même JSON octet pour octet. Voir [code](run.py) et [métriques](metrics.json), avec hashes d'entrées et des cohortes identiques à l'essai initial. SHA-256 du code exécuté : `b2b11cb4052f8282882b2e204919bfa97aecb5f53db7bf7baaf4018bca732ffe`, des métriques : `0b3079d6d93ab57237e1a16d113d5be0c7b328718bed6e1d3f445e7ee63346b2`. Ni entraînement ni évaluation sur la réserve 2022–26.
