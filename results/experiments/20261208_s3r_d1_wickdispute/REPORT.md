# D1-390 WICKDISPUTE — deux lecteurs de la même trajectoire
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/wickdispute_d1.py) · [Agrégats](metrics.json)

Le vote des corps horaires et la mèche dominante du bloc de quatre heures s'opposent dans 32,88 % des blocs, contre 29,53 % avec rotation des trois premières mèches. Au moins un statut de désaccord change dans 58,09 % des fenêtres ajustables. Les deux lecteurs ne sont donc pas interchangeables, mais expliciter leurs désaccords ne rend pas la direction plus prévisible.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs TWIN |
|---|---:|---:|---:|
| Désaccord synchronisé | 53,351 % | 0,248093 | 188 |
| Désaccord permuté | 53,444 % | 0,248006 | 203 |
| Deux lecteurs, sans désaccord explicite | 53,376 % | 0,247952 | 209 |
| TWIN | 54,521 % | 0,247736 | 0 |

1 826 jours, dont 1 706 ajustables. Écart vs TWIN −1,170 point, IC 95 % par mois [−2,847 ; +0,569] points. Aucun gain directionnel ni de calibration sur ce test. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/wickdispute_d1.py daily390/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet ; SHA-256 agrégat `f29f1adc43ebba21735d2200ed2656e9b6ba9c0166ee14324c871b34548e27ba`, archive privée `dbf3726931a448938e6bcf4f2dd129851f81e8ad51aa37514586458ecff3e70f`. Aucune prévision individuelle publiée.
