# Pile de transitions H1 et support légal : aucune décision nouvelle par le lissage

Préenregistrement f1108186b404699469faf6d112dcec4698111305. 16/16 SHA, 65 536 mots binaires exhaustifs et 364 contrôles de préfixe, 4215 cibles TRAIN, 2 × 1 335 TEST. Deux exécutions 8,367 et 7,742 s, sorties identiques SHA-256 `b35197646080c20e135404ac791608022119412f3ad85976b1af49ff9e58c30c`. Python/NumPy 2.3.5, 1 CPU, aucune réserve. 24 scores (4 témoins LAST/COUNT dont BA reproduites au millième de point du lot volume, 20 nouvelles évaluations). Ce décompte inclut les équivalences observées, pas 24 signaux distincts.

Support nominal (LAST/COUNT/MASK/RECENT/FIRST/ROT/REVERSE) = 2/18/32/1250/1250/1250/1250 ; support réalisable = 2/16/16/28/46/28/28. Le contrôle de support ne dépend pas des observations de marché ; FIRST et RECENT ont des cardinalités réalisables différentes, ce qui empêche d'attribuer toute différence brute à l'ordre seul. Train effectivement observé 2/15/6/18/36/18/18. Aucun code inédit TEST sur les sept alphabets dans les deux fenêtres. Le code RECENT diffère de FIRST sur 1304/1313 origines et de ROT sur 854/910, ce ne sont pas des décisions.

## 2019AugSep, 1335 heures

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs MASK | vs FIRST | vs ROT | changements vs nominal |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | 0.098 | -0.907 | 0.000 | 0 |
| COUNT | 55.268 | 4/0 | 0.078 | 0.372 | -0.636 | 0.078 | 0 |
| MASK | 54.011 | 11/22 | -1.895 | 0.000 | -1.786 | -1.895 | 0 |
| RECENT | 54.248 | 48/54 | -2.207 | -0.984 | -1.850 | -2.207 | 0 |
| FIRST | 54.530 | 50/58 | -1.896 | -0.931 | 0.000 | -1.896 | 0 |
| ROT | 54.954 | 0/0 | 0.000 | 0.098 | -0.907 | 0.000 | 0 |
| REVERSE | 54.454 | 4/10 | -1.026 | -0.075 | -1.325 | -1.026 | 0 |
| MASK-LEGAL | 54.011 | 11/22 | -1.895 | 0.000 | -1.786 | -1.895 | 0 |
| RECENT-LEGAL | 54.248 | 48/54 | -2.207 | -0.984 | -1.850 | -2.207 | 0 |
| FIRST-LEGAL | 54.530 | 50/58 | -1.896 | -0.931 | 0.000 | -1.896 | 0 |
| ROT-LEGAL | 54.954 | 0/0 | 0.000 | 0.098 | -0.907 | 0.000 | 0 |
| REVERSE-LEGAL | 54.454 | 4/10 | -1.026 | -0.075 | -1.325 | -1.026 | 0 |

## 2019NovDec, 1335 heures

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs MASK | vs FIRST | vs ROT | changements vs nominal |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | 0.052 | 0.186 | 0.000 | 0 |
| COUNT | 57.022 | 1/1 | -0.149 | 0.002 | 0.184 | -0.149 | 0 |
| MASK | 56.544 | 7/13 | -0.914 | 0.000 | -0.254 | -0.914 | 0 |
| RECENT | 57.528 | 50/42 | -0.461 | -0.019 | 0.359 | -0.461 | 0 |
| FIRST | 55.700 | 40/59 | -2.493 | -2.022 | 0.000 | -2.493 | 0 |
| ROT | 57.019 | 0/0 | 0.000 | 0.052 | 0.186 | 0.000 | 0 |
| REVERSE | 56.933 | 4/5 | -0.463 | 0.139 | 0.053 | -0.463 | 0 |
| MASK-LEGAL | 56.544 | 7/13 | -0.914 | 0.000 | -0.254 | -0.914 | 0 |
| RECENT-LEGAL | 57.528 | 50/42 | -0.461 | -0.019 | 0.359 | -0.461 | 0 |
| FIRST-LEGAL | 55.700 | 40/59 | -2.493 | -2.022 | 0.000 | -2.493 | 0 |
| ROT-LEGAL | 57.019 | 0/0 | 0.000 | 0.052 | 0.186 | 0.000 | 0 |
| REVERSE-LEGAL | 56.933 | 4/5 | -0.463 | 0.139 | 0.053 | -0.463 | 0 |

Sur 10 paires légal/nominal (cinq familles, deux fenêtres), zéro changement de décision exact. Redistribution aux seules cellules réalisables ne constitue pas un nouveau signal dans cette cohorte, même lorsque la majorité des codes nominaux sont impossibles. RECENT récent : 57,528 % contre 57,019 % (50 réparations, 42 dommages, borne −0,461 pp), comparé à FIRST borne +0,359 pp mais à MASK −0,019 pp ; sur août–septembre 54,248 % contre 54,954 %, borne −2,207 pp. ROT = LAST sur les deux fenêtres. Pas de transport, ni 60 %, ni supériorité robuste face aux témoins, aucune promotion. Le seuil de réception réel des données historiques n'est pas démontré. CUT non apparié, ne pas déduire une rentabilité. Réserve fermée.

Rejouer : `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. Agrégats uniquement.
