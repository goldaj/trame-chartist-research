# J+1 · La médiane rapproche le quartile, sans rendre le prochain token plus exact

| Mélange et année | Distance moyenne : mode → médiane | Erreurs d’au moins deux quartiles | Tokens exacts : mode → médiane |
|---|---:|---:|---:|
| Poids actualisés, 2020 | 1,126 → 0,825 | 122 → 58 | 58 → 69 |
| Poids actualisés, 2021 | 1,145 → 0,929 | 122 → 62 | 66 → 41 |
| Poids égaux, 2020 | 1,219 → 0,833 | 133 → 61 | 55 → 69 |
| Poids égaux, 2021 | 1,156 → 0,904 | 126 → 64 | 66 → 50 |

À probabilités inchangées, le décodeur médian réduit presque de moitié les gros écarts. La réduction de distance est nette dans les quatre comparaisons par blocs de mois, mais le gain d’exactitude ne se répète pas. La perte du mélange actualisé en 2021 est de **25 tokens** (intervalle apparié de −12,50 à −1,67 point d’exactitude). On conserve donc deux lectures séparées : le mode est cohérent avec l’objectif du **token exact**, la médiane sert à estimer une amplitude physiquement plus proche en moyenne. Ne pas traiter la seconde comme un meilleur taux de bonnes réponses.

Les distributions de [l’essai parent](../20261216_d1_token_expert_feedback/REPORT.md), la log-perte et le signe TWIN ne changent pas. Précontrôle UTC passé, aucun accès à la réserve ni fit nouveau. [Calcul](check.py) · [Chiffres](results.json) · [Protocole](PROTOCOL.md).
