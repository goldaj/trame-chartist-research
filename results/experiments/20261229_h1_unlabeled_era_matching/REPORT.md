# Rapprochement d'époques non étiquetées H+1

Protocole fixé avant fit. Deux replays strictement identiques, 16 SHA, 256 mots binaires exhaustifs et 367 contrôles de préfixe. Six mois TRAIN 2018 : 643/672/744/720/744/720 origines (4 243), 4 416 origines juillet–décembre inutilisées ; deux DEV 2019 de 1 363 heures. LAST est le dernier signe ; COUNT8 est ici le nombre de signes positifs sur huit, sans concaténation du dernier signe (pas le COUNT8 joint de certains lots précédents). Historiques causaux de 90 contextes, sélection par distribution complète des mots ou des comptes sans label DEV. Garde des segments distincts et cible close suivant.

| Bras | Août–septembre BA % | Novembre–décembre BA % | Borne inf. vs LAST en pp (1 / 2) |
|---|---:|---:|---:|
| LAST-FULL | 54.996 | 56.800 | 0.000 / 0.000 |
| COUNT-FULL | 51.912 | 54.293 | -5.652 / -4.903 |
| LAST-RECENT | 54.996 | 56.800 | 0.000 / 0.000 |
| COUNT-RECENT | 50.620 | 54.404 | -6.751 / -4.806 |
| LAST-NEARCOUNT | 54.996 | 56.800 | 0.000 / 0.000 |
| COUNT-NEARCOUNT | 53.408 | 51.674 | -4.699 / -7.828 |
| LAST-NEARWORD | 54.996 | 56.800 | 0.000 / 0.000 |
| COUNT-NEARWORD | 51.465 | 52.478 | -6.632 / -7.217 |
| LAST-FARWORD | 54.996 | 56.800 | 0.000 / 0.000 |
| COUNT-FARWORD | 50.017 | 49.206 | -7.918 / -10.806 |

**Résultat négatif.** Les cinq décodeurs LAST sont exactement identiques à chaque horizon malgré 1 030/996 origines où le mois choisi par compte et mot diffère. Les deux méthodes changent respectivement de mois 47/91 puis 141/105 fois. COUNT-NEARCOUNT gagne descriptivement contre COUNT-FULL et l'éloigné dans la première fenêtre, mais borne vs COUNT-FULL −1,091 pp et vs LAST −4,699 pp ; seconde fenêtre 51,674 % et −7,828 pp vs LAST. Même COUNT-NEARWORD, meilleur que l'éloigné en seconde fenêtre (borne +0,574 pp), perd face à LAST. Le rapprochement des contextes peut modifier le choix sans modifier aucune décision LAST ; il ne valide pas une relation directionnelle transportable. Toutes les valeurs hors support, CUT et TWIN non comparés directement ici. Ne pas sélectionner une durée a posteriori. Réserve fermée ; aucune promotion.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json)
