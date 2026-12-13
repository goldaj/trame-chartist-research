# J+1 — à taille et âge fixés, le choix des dates compte

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [AGEMATCH](../20261209_s3r_d1_agematch/REPORT.md)

Même ANAGRAMCUT, même décodeur, mêmes 1 826 jours. Les deux familles prennent exactement 352 jours anciens et 353 récents avec les douze graines figées.

| Entraînement | Min / médiane / max BA | Au-dessus de TWIN |
|---|---:|---:|
| Tirages par blocs de 14 jours | 53,284 / 53,750 / 54,648 % | 1/12 |
| Tirages de jours individuels | 52,810 / 53,572 / 54,622 % | 1/12 |
| Mélange mécanique D1-739 | 51,471 % | non |
| Long complet, 1 433 jours | 54,013 % | non |
| TWIN | 54,521 % | repère |

Même taille et même séparation avant/après 2015 : les deux familles dépassent systématiquement le mélange mécanique et la différence avec TRAIN long passe de 2,542 points à 0,263 ou 0,441 point selon la médiane retenue. La date des exemples explique une part importante de ce contraste, mais ce test ne sépare toujours pas un effet pur de taille : il compare un seul jeu long et deux modes d'échantillonnage, et ne constitue pas un test de significativité. Pas de sélection de graine ; les deux valeurs extrêmes au-dessus de TWIN sont descriptives. Précontrôle UTC réussi, deux replays de la sélection et des ajustements exacts, réserve fermée.