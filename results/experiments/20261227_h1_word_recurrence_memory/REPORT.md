# Transfert horaire de la mémoire de récurrence

Protocole avant fit fff1a0a0d6340d285f4cff6953cbc86b0a757e66. 7168 fixtures préfixe et scalaire, 16 SHA, deux replays identiques. Trois segments continus, réinitialisation aux trous, amorçage commun de 68 rendements ; 8690 TRAIN, 1394 heures par fenêtre DEV, 7 fits et 14 évaluations.

| Fenêtre | N | AGE vs disjoint | AGE vs retard | LAST | WORD4 | AGE | DISJOINT | FRÉQUENCE | WORD-AGE | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1394 | 173 | 609 | 54,846 % | 54,404 % | 54,846 % | 54,846 % | 54,846 % | 55,466 % | 54,846 % |
| 2019NovDec | 1394 | 195 | 659 | 56,827 % | 55,505 % | 56,827 % | 56,827 % | 56,827 % | 55,269 % | 56,827 % |

AGE, DISJOINT-AGE, FREQUENCY et LAG-AGE reproduisent exactement LAST sur les deux fenêtres (54,846 et 56,827 %) malgré les différences de symboles. WORD-AGE utilise les 64 états nominaux en TRAIN ; 55,466 % en août/septembre, borne −1,126 pp vs LAST ; novembre/décembre 55,269 %, borne −3,072 pp. Structure non triviale mais pas de gain transporté. Même support pour tous ; ces 2788 heures ne sont pas la cohorte des références gelées. Aucun 60 % confirmé, réserve fermée, CUT non apparié. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
