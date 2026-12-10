# VALID · Quand les probabilités bougent sans améliorer les décisions
Sur quatre candidats gelés, on vérifie si les faibles différences de Brier concordent avec la précision équilibrée (BA), la perte log et le classement AUC. Écart candidat moins référence ; négatif est meilleur seulement pour les deux pertes.

| Essai | Δ BA, points | Δ AUC, points | Δ Brier × 10⁶ | Δ perte log, millibits |
|---|---:|---:|---:|---:|
| H1-938 | +0,012 | +0,005 | −6,55 | −0,019 |
| H1-939 | −0,015 | +0,003 | −3,99 | −0,012 |
| D1-853 | −0,169 | +0,348 | −168,34 | −0,487 |
| D1-854 | −0,873 | +0,240 | −41,14 | −0,119 |

Les huit intervalles mensuels appariés des différences de perte incluent zéro. Par exemple à J+1, PALIRUN dégrade le Brier sur les 94 décisions qui changent, et gagne plus qu'il ne perd sur celles qui restent identiques. Une meilleure perte agrégée n'est donc pas nécessairement un meilleur ensemble de décisions au seuil du protocole. L'AUC mesure un classement, pas la calibration ou la précision au seuil ; pas d'intervalle AUC calculé ici. Ne sélectionner aucun candidat au vu de ces diagnostics postérieurs : priorité inchangée à la précision équilibrée indépendante.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_multimetric.py) · [Résultats et empreintes](metrics.json). Deux exécutions identiques, sans réentraînement et sans ouvrir la réserve. Le code prend les archives privées originales dans l'ordre H1-938, H1-939, D1-853, D1-854.
