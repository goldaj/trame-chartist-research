# Durée des séries H+1 — transfert historique

Protocole gelé `7539d72cc8b85565dd91cedfab89c4f6556bd33c`. 16 SHA, 4 096 fixtures, 8 734 TRAIN 2018, deux fenêtres DEV 2019 de 1 438 origines chacune. 14 évaluations, témoins appariés. La nature du code de signe est strictement causale, limite idéale de réception à la clôture (non attestée en production). Aucune réserve 2022–2026.

| Lot | Bras | BA | NLL | Réparations/dégradations vs LAST | Borne basse 95 % |
|---|---|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 % | 0.68857 | 0/0 | 0,000 pp |
| 2019AugSep | AGE | 55,015 % | 0.68837 | 0/0 | 0,000 pp |
| 2019AugSep | PREV | 55,015 % | 0.68876 | 0/0 | 0,000 pp |
| 2019AugSep | JOINT | 54,765 % | 0.68761 | 64/71 | -1,651 pp |
| 2019AugSep | LAG | 55,015 % | 0.69010 | 0/0 | 0,000 pp |
| 2019AugSep | COUNT | 55,015 % | 0.69010 | 0/0 | 0,000 pp |
| 2019AugSep | OPPOSITE_COUNT | 55,015 % | 0.69010 | 0/0 | 0,000 pp |
| 2019NovDec | LAST | 56,893 % | 0.68372 | 0/0 | 0,000 pp |
| 2019NovDec | AGE | 56,893 % | 0.68383 | 0/0 | 0,000 pp |
| 2019NovDec | PREV | 56,893 % | 0.68360 | 0/0 | 0,000 pp |
| 2019NovDec | JOINT | 54,889 % | 0.68761 | 54/84 | -3,285 pp |
| 2019NovDec | LAG | 56,893 % | 0.68420 | 0/0 | 0,000 pp |
| 2019NovDec | COUNT | 56,893 % | 0.68420 | 0/0 | 0,000 pp |
| 2019NovDec | OPPOSITE_COUNT | 56,893 % | 0.68420 | 0/0 | 0,000 pp |

AGE et PREV distinguent 892 puis 864 cas comme états, mais les six bras non joints produisent les mêmes décisions que LAST. L'association conjointe dégrade : −7 puis −30 cas nets, bornes −1,651 et −3,285 pp. LAG, COUNT et OPPOSITE_COUNT donnent également la même NLL, attendu car les trois décomptes sont des renumérotations bijectives conditionnellement au dernier signe. Ne pas compter ces témoins comme nouvelles grammaires indépendantes. La petite variation NLL de PREV ou AGE n'est pas un gain directionnel. La série précédente n'est pas entièrement visible si le bloc courant couvre toute la fenêtre ; aucun seuil modifié après résultat. Aucun 60 % confirmé ni port recommandé. CUT gelé 55,308 % descriptif seulement ; vecteurs exacts non appariés.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Exécution Python, thread CPU unique, budget 60 s ; voir SHA des entrées dans le code. Pas de prix ni vecteur par origine publié.
