# Compte des pairs : retour de vérité après chaque clôture

64 ajustements/rejeux (32 fixes en parité exacte BA et appariement avec le lot 125, 32 ONLINE). Quatre actifs, fenêtres 2019 et 2020/21, sources 16 SHA natives pré-2022, pas de téléchargement, réserve fermée. La prédiction est produite avant l'ajout de la vraie réponse, fixture réussie. Seule la mise à jour des comptes change : aucune modification des découpages, seuils ni réévaluation. Les dates ont déjà été explorées, pas de validation indépendante.

| Cible | TEST | modèle | FIXED BA | ONLINE BA | borne gain vs propre fixe (pp) | changements | gain NLL vs fixe (nat) | borne NLL |
|---|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | LAST | 51.005 % | 51.005 % | 0.000 | 0 | 0.000970 | -0.001446 |
| BTC | 2019 | MAJ | 51.005 % | 51.005 % | 0.000 | 0 | 0.002174 | -0.001476 |
| BTC | 2019 | COUNT | 51.968 % | 51.121 % | -1.500 | 3 | -0.000274 | -0.005167 |
| BTC | 2019 | FULL | 51.420 % | 51.653 % | -0.891 | 5 | 0.005729 | -0.003416 |
| ETH | 2019 | LAST | 56.510 % | 56.510 % | 0.000 | 0 | -0.000854 | -0.002414 |
| ETH | 2019 | MAJ | 54.276 % | 54.884 % | -0.546 | 6 | 0.001620 | -0.001928 |
| ETH | 2019 | COUNT | 53.396 % | 54.218 % | -1.282 | 36 | 0.007529 | 0.000595 |
| ETH | 2019 | FULL | 53.689 % | 53.307 % | -2.010 | 21 | 0.015829 | 0.003301 |
| XRP | 2019 | LAST | 58.100 % | 58.100 % | 0.000 | 0 | -0.000859 | -0.002180 |
| XRP | 2019 | MAJ | 58.937 % | 58.937 % | 0.000 | 0 | -0.000032 | -0.002606 |
| XRP | 2019 | COUNT | 56.267 % | 56.207 % | -2.483 | 28 | 0.006928 | -0.000571 |
| XRP | 2019 | FULL | 57.119 % | 56.501 % | -1.978 | 15 | 0.008587 | -0.005087 |
| LTC | 2019 | LAST | 53.709 % | 53.709 % | 0.000 | 0 | -0.000443 | -0.002045 |
| LTC | 2019 | MAJ | 53.311 % | 53.086 % | -1.460 | 13 | 0.001324 | -0.002343 |
| LTC | 2019 | COUNT | 53.086 % | 53.078 % | -2.740 | 44 | 0.004866 | -0.000975 |
| LTC | 2019 | FULL | 56.344 % | 56.366 % | -1.614 | 14 | 0.011070 | -0.002143 |
| BTC | 2020–2021 | LAST | 57.362 % | 57.362 % | 0.000 | 0 | 0.001213 | -0.001290 |
| BTC | 2020–2021 | MAJ | 57.362 % | 57.132 % | -1.125 | 15 | 0.003829 | 0.000545 |
| BTC | 2020–2021 | COUNT | 59.011 % | 58.762 % | -1.076 | 9 | 0.004224 | -0.000006 |
| BTC | 2020–2021 | FULL | 57.515 % | 56.865 % | -1.972 | 30 | 0.007505 | 0.001195 |
| ETH | 2020–2021 | LAST | 55.271 % | 55.271 % | 0.000 | 0 | -0.000275 | -0.000891 |
| ETH | 2020–2021 | MAJ | 57.538 % | 57.745 % | -0.757 | 25 | 0.000791 | -0.000954 |
| ETH | 2020–2021 | COUNT | 55.506 % | 57.109 % | 0.196 | 48 | 0.005564 | 0.002352 |
| ETH | 2020–2021 | FULL | 53.158 % | 55.050 % | 0.074 | 79 | 0.009769 | 0.005321 |
| XRP | 2020–2021 | LAST | 56.684 % | 56.684 % | 0.000 | 0 | -0.000287 | -0.000838 |
| XRP | 2020–2021 | MAJ | 57.538 % | 57.538 % | 0.000 | 0 | -0.000896 | -0.001668 |
| XRP | 2020–2021 | COUNT | 57.029 % | 56.761 % | -1.179 | 19 | 0.000973 | -0.001204 |
| XRP | 2020–2021 | FULL | 56.366 % | 55.543 % | -1.909 | 30 | 0.000864 | -0.002758 |
| LTC | 2020–2021 | LAST | 53.245 % | 53.245 % | 0.000 | 0 | -0.000088 | -0.000668 |
| LTC | 2020–2021 | MAJ | 54.245 % | 54.245 % | 0.000 | 0 | -0.000729 | -0.001479 |
| LTC | 2020–2021 | COUNT | 51.533 % | 53.393 % | 0.335 | 80 | 0.001553 | -0.000328 |
| LTC | 2020–2021 | FULL | 53.628 % | 53.437 % | -1.657 | 37 | 0.004066 | -0.000004 |

**BTC COUNT :** récent 58,762 % en ONLINE contre 59,011 % fixe, 9 décisions changées, borne −1,076 pp. L'ONLINE garde un petit avantage exploratoire vs LAST fixe/online 57,362 % (borne +0,154 pp), mais ne dépasse pas son propre fixe. Gain NLL +0,004224 nat, borne −0,000006, quasi nulle négative, non confirmé. En 2019, ONLINE COUNT 51,121 % contre 51,968 % fixe, borne négative ; aucun transport de la mise à jour. LAST conserve exactement les mêmes directions avec feedback dans les deux fenêtres.

**ETH 2020/21** COUNT online passe de 55,506 à 57,109 %, borne +0,196 pp vs fixe, +0,102 pp vs LAST online ; NLL +0,005564 nat, borne +0,002352. En revanche MAJ online 57,745 % en brut, et 2019 COUNT online ne dépasse pas LAST, donc pas de gain transporté. FULL pour ETH récent améliore NLL et propre score, mais reste en dessous de LAST. LTC COUNT récent bat propre fixe, pas LAST. Sur le total, aucun modèle de feedback ne démontre un avantage sur les témoins à travers les deux périodes. La correction probabiliste et la décision directionnelle restent dissociées. Aucun 60 % confirmé, pas de promotion ni de retune. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
