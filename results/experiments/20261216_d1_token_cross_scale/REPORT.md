# J+1 · Le gain de token par échelle récente ne se transpose pas

| Token exact (direction TWIN et quartile d’amplitude) | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| Fréquences globales mises à jour | 15,847 % | 14,521 % |
| Contexte médiane 7 jours, mis à jour | 16,120 % | 14,521 % |
| Contexte de dispersion 24 heures, mis à jour | 14,208 % | **17,534 %** |
| Jour de semaine, mis à jour | **17,760 %** | 15,068 % |

La médiane 7 jours ne change qu’un token juste par rapport au témoin global en 2020 et aucun en 2021. Comme à H+1, réapprendre ses fréquences n’a changé aucune décision d’amplitude par rapport au même contexte figé. La dispersion intrajournalière récupère 11 tokens sur 365 en 2021, intervalle apparié mensuel **−1,38 à +7,84 points**, et en perd 6 sur 366 en 2020. Elle réduit légèrement la log-perte d’amplitude sur les deux lots mais ne donne pas de gain exact répliqué. Le calendrier n’est pas concluant non plus.

Le signe TWIN ne change jamais. L’alphabet, la mutation des réponses futures et le précontrôle UTC passent ; réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_loader.py`.
