# D1-395 SHOCKGATE — choisir une grammaire après un mouvement concentré
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/shockgate_d1.py) · [Agrégats](metrics.json)

Sur 1 826 jours, le masque commun autorise le choix sur 1 581 jours. Les deux portes activent le vote uniforme [D1-380](../20261208_s3r_d1_hourskill/REPORT.md) sur 450 jours chacune (28,46 % du masque), mais les deux modèles votent le plus souvent dans le même sens.

| Bras | Exactitude équilibrée | Brier | Corrigées / dégradées vs TWIN |
|---|---:|---:|---:|
| Porte lors d'un mouvement concentré actuel | 54,580 % | 0,247742 | 3 / 2 |
| Même porte alimentée par la veille | 54,571 % | 0,247736 | 5 / 4 |
| Vote uniforme systématique sur le masque commun | 54,741 % | 0,247782 | 11 / 7 |
| TWIN | 54,521 % | 0,247736 | 0 / 0 |

Écart vs la porte retardée de +0,008 point, IC 95 % par mois [−0,273 ; +0,314] point. Rien n'établit que cette situation permette de choisir la meilleure grammaire. Le score du vote systématique ci-dessus porte sur le masque commun et n'est pas le score D1-380 sur son propre masque. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/shockgate_d1.py daily395/a`, avec l'archive privée du vote uniforme D1-380 vérifiée par hachage. Deux répétitions exactes ; SHA-256 agrégat `bcb86887fe5d345048760d6c058634c295dda09e31237b07708485a7ae298cd1`, archive privée `cad71e119ce66dc30c989cc413ffce14df5ab0dc185fe7b59faf571986a5a71e`. Aucune prévision individuelle publiée.
