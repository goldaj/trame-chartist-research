# D1-519 · FUSIONFOOTPRINT

Audit sans nouvel entraînement de [D1-504](../20261208_s3r_d1_trifamilytoken/REPORT.md), positions, labels et probabilités de référence vérifiés par égalité exacte. **Les neuf décisions changées sont toutes hors des 23 jours où le terme triple était non nul. Trois sont même en dehors de tout terme d’interaction non nul** (une réparation et deux dégradations). Le réajustement partagé modifie les probabilités sur les 1 324 jours ajustables sans terme actif, pas seulement quand une interaction est présente. Cela ne permet pas de dire ce que ferait le triple seul, et n’exclut pas un effet indirect des paires et du triple sur les coefficients communs.

| Masque | Jours | Éditions BLS présentes | Décisions changées | Plafond rétrospectif si toutes les erreurs TWIN du masque étaient corrigées |
|---|---:|---:|---:|---:|
| Triple non nul | 23 | 11 | 0 | 55,105 % |
| ETH et BLS disponibles | 84 | 14 | 4 | 56,631 % |
| Prix × ETH non nul | 223 | 11 | 0 | 59,445 % |
| Prix × BLS non nul | 162 | 45 | 4 | 58,462 % |
| Au moins un terme non nul | 382 | 45 | 6 | 63,259 % |

Les plafonds ne sont pas atteints ni des modèles : le calcul utilise les vraies réponses pour simuler des réparations parfaites, et conserve TWIN hors masque. Le meilleur plafond constaté sur leur union est inférieur à 70 %. Chercher une couverture plus large avant de rejouer le triple ; un essai d’attribution par correction isolée ne pourra juger que les jours actifs. Les coefficients déjà ajustés ne séparent pas ce qui résulte de l'interaction elle-même.

Fixture de refit hors masque et de correctif gelé bit-identique, deux rejouabilités exactes : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.fusionfootprint_d1` après replay de D1-504. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/fusionfootprint_d1.py)
