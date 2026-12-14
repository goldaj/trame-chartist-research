# H+1 · Les trois phases ont trop peu de polarités non nulles

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | CUT | Orientation | Phase triée | Sens net | Dernier pas |
|---|---:|---:|---:|---:|---:|---:|
| long (224 tokens actifs) | 2020 | 56.819 % | 56.819 % | 56.819 % | 56.819 % | 56.853 % |
| long (224 tokens actifs) | 2021 | 53.813 % | 53.825 % | 53.813 % | 53.848 % | 53.848 % |
| near (47 tokens actifs) | 2021 | 53.813 % | 53.825 % | 53.813 % | 53.836 % | 53.883 % |

148 et 137 émissions, dont 48 et 41 précoces. **Aucune** précoce n’a une orientation non nulle, comme dans la preuve synthétique ; le tri ne garde aucune polarité sur les mêmes masques. Les 47 et 60 orientations non nulles de suivi ne changent aucune décision pour le modèle long en 2020, et seulement trois en 2021 (2/1 corrections/dégradations). Le témoin plus simple du dernier pas peut produire autant ou plus de bonnes décisions, sans effet robuste. Un quantile nul sous le modèle long correspond à trop peu de bascules, pas à une borne positive de confirmation.

Les références CUT, l’horloge et la stabilité de préfixe passent. Avec ce contrat, la grammaire n’a pas un support suffisant pour une promotion causale. Réexécuter `python check.py DOSSIER_MINUTES CUT54.npz`. Aucun prix ou cas unitaire, aucun ordre ni réserve.
