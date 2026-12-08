# D1-407 SHEARWORD — deux contrôles différents en apparence seulement
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/shearword_d1.py) · [Agrégats](metrics.json)

Chaque bougie compose deux petits cisaillements obtenus du retour et du volume relatifs. Inverser les opérations modifie la matrice dans 100 % des fenêtres ajustables, sans gain de direction.

| Bras | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| Prix puis volume | 52,817 % | 0,247789 | 215 |
| Volume puis prix | 52,766 % | 0,247848 | 208 |
| Heures inversées | 52,766 % | 0,247848 | 208 |
| Marges seules | 52,707 % | 0,247774 | 188 |
| TWIN | 54,521 % | 0,247736 | 0 |

Les deux témoins sont **équivalents pour ce décodeur** : inverser toute la chaîne des opérations revient ici à transposer la matrice et échanger les deux axes. On obtient les mêmes quatre champs à permutation de la diagonale près. Contrôle après calcul : sur 64 chemins synthétiques, écart maximal 8,9×10⁻¹⁶ après permutation ; leurs probabilités historiques diffèrent d'au plus 1,2×10⁻¹⁶. Ce ne sont donc pas deux preuves indépendantes. La construction principale est à −1,704 point de TWIN, IC 95 % par mois [−3,111 ; −0,274] points. Réserve fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/shearword_d1.py daily407/a`. Fixtures et hachages vérifiés. Deux répétitions exactes ; SHA-256 agrégat `155eb65fa2704b664d2e7a36a31740c0ef51d5c706269d18ebbbb32202660cda`, archive privée `2132dd7eb0fe25da0c11bd806e4111449112fe61b7738321bcb223dcae7f17c0`.
