# J+1 — La médiane de six blocs ne bat pas TWIN
Même prochaine clôture UTC, même contexte (huit cellules), même seuil TWIN, mêmes 366/365 observations. Le modèle apprend à partir des réponses déjà closes.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | **56,65 %** | **55,70 %** |
| Compteur global 180 jours | 54,05 % | 54,23 % |
| Moyenne de six blocs de 30 jours | 54,78 % | 54,25 % |
| Médiane de six blocs de 30 jours | 56,14 % | 53,48 % |

Le changement de décodeur améliore la direction contre le compteur global en 2020 et la dégrade en 2021. La médiane améliore le Brier du compteur global dans les deux lots, avec intervalle apparié positif uniquement en 2021 ; en 2021 elle ne bat pas TWIN sur le Brier non plus. Sur 44 puis 28 décisions modifiées contre TWIN, elle répare 22 et 10 erreurs mais en ajoute 22 et 18. Le freinage des valeurs extrêmes reste un contrôle, pas un candidat retenu.

UTC, empreinte source et mutation de réponse future vérifiés, initialisation 1 068 cas. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Compteur parent](../20261215_d1_prequential_hierarchical_shape_counts/REPORT.md). Réserve fermée.
