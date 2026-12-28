# H+1 — Rapport de contre-excursion : structure distincte, aucun effet directionnel supplémentaire

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](METRICS.json). 16 SHA, parité parfaite des fixtures J+1 (6 561 mots, 6 états, 680 différences ROT et 4 794 EFF). Deux replays JSON identiques SHA-256 `12f690e69a017e8211d880fd7d8ff12cb8350da5c691a5449881276e50c08f91`. 18 évaluations (9 bras × 2 fenêtres), 8 734 TRAIN et deux DEV de 1 438 origines. Réserve fermée.

| Cohorte | COUNTER actif | ≠ EFF | ≠ ROT | ≠ LAG |
|---|---:|---:|---:|---:|
| 2019AugSep | 653 | 1217 | 126 | 297 |
| 2019NovDec | 688 | 1215 | 133 | 295 |

| Cohorte | Bras | BA % | NLL | R/H vs LAST | Borne inf. vs LAST (pp) | Flips vs DOM |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 | 0.68857 | 0/0 | 0,000 | 3 |
| 2019AugSep | COUNT8 | 55,443 | 0.68936 | 6/0 | 0,143 | 9 |
| 2019AugSep | NET | 55,015 | 0.68886 | 0/0 | 0,000 | 3 |
| 2019AugSep | DOM | 55,077 | 0.68899 | 2/1 | -0,148 | 0 |
| 2019AugSep | EFF | 55,015 | 0.68852 | 0/0 | 0,000 | 3 |
| 2019AugSep | COUNTER | 55,015 | 0.68837 | 0/0 | 0,000 | 3 |
| 2019AugSep | JOINT | 55,077 | 0.68883 | 2/1 | -0,148 | 0 |
| 2019AugSep | ROT | 55,015 | 0.68845 | 0/0 | 0,000 | 3 |
| 2019AugSep | LAG | 55,015 | 0.68852 | 0/0 | 0,000 | 3 |
| 2019NovDec | LAST | 56,893 | 0.68372 | 0/0 | 0,000 | 5 |
| 2019NovDec | COUNT8 | 56,754 | 0.68311 | 1/3 | -0,351 | 9 |
| 2019NovDec | NET | 56,893 | 0.68085 | 0/0 | 0,000 | 5 |
| 2019NovDec | DOM | 56,959 | 0.68231 | 3/2 | -0,215 | 0 |
| 2019NovDec | EFF | 56,893 | 0.68414 | 0/0 | 0,000 | 5 |
| 2019NovDec | COUNTER | 56,893 | 0.68362 | 0/0 | 0,000 | 5 |
| 2019NovDec | JOINT | 56,959 | 0.68134 | 3/2 | -0,215 | 0 |
| 2019NovDec | ROT | 56,893 | 0.68365 | 0/0 | 0,000 | 5 |
| 2019NovDec | LAG | 56,893 | 0.68354 | 0/0 | 0,000 | 5 |

COUNTER, EFF, NET, ROT et LAG reproduisent exactement LAST sur les deux fenêtres (55,015/56,893 %). JOINT reproduit exactement DOM sur les deux fenêtres, malgré l'information de l'excursion opposée (2R/1H puis 3R/2H contre LAST, bornes −0,148 et −0,215 pp). COUNTER donne des symboles distincts de ROT 126/133 fois et EFF 1 217/1 215 fois ; le décodeur ne crée aucune bascule utile supplémentaire. COUNT8 : 55,443 % (+6R/0H, borne +0,143 pp) puis 56,754 % (1R/3H, négatif), comme dans le lot Haar H1 sur même support. Ne pas traiter la répétition de ce même témoin comme un nouveau gain. J+1 a aussi échoué au transport récent. CUT55,308 % descriptif seulement ; aucun 60 % confirmé. Aucune conclusion financière.
