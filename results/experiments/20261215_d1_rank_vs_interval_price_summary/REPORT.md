# BTC J+1 : le rang joue en 2021, mais ne bat pas TWIN

Rejeu à variables et seuil natif identiques du résumé normalisé. Au lieu de garder les écarts d'amplitude, on encode le rang dans le TRAIN, ou son regroupement en 5/9 cases. Chaque version conserve le même nombre de colonnes et le même ridge ; aucune case n'est ajustée sur MONITOR.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résumé amplitude normalisée | 59,752 % | 54,320 % |
| Rang continu | 58,311 % | 55,684 % |
| Cinq cases | 57,343 % | 55,684 % |
| Neuf cases | 59,022 % | 55,684 % |

Les trois alphabets récupèrent **1,364 point** contre l’amplitude normalisée en 2021, sans dépasser TWIN (−0,014 point). Ils dégradent tous le résultat 2020 par rapport à l’amplitude. Sous des scores 2021 identiques se cachent des bascules : 19/19/21 versus amplitude. Le rang continu améliore le Brier contre TWIN les deux années mais cela ne valide pas la direction. Le rang peut contrebalancer la sensibilité aux valeurs extrêmes ; le résultat dépend de la période et ne permet pas de choisir le bon alphabet à l’avance.

Contrôles des rangs égaux ou hors support, invariance affine croissante et UTC, BA du résumé normalisé reproduite. Aucun accès à la réserve ni prédictions unitaires. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py` depuis le miroir.
