# D1 — Séparer le token exact de la direction évite des inversions injustifiées

| Amplitude | Token exact 2020 | Token exact 2021 | Sens modal 2020 | Sens modal 2021 |
|---|---:|---:|---:|---:|
| Fréquence globale figée par direction | 23,497 % | 17,260 % | 55,941 % | 55,444 % |
| Fréquence globale mise à jour après clôture | 22,404 % | 15,616 % | 55,164 % | 52,753 % |
| Dernier token, compteurs figés | 19,672 % | 15,616 % | 52,163 % | 54,844 % |
| Dernier token, compteurs mis à jour après clôture | 19,672 % | 16,438 % | 52,400 % | 55,071 % |
| Direction marginale TWIN (tous les bras) | n/a | n/a | **56,652 %** | **55,698 %** |

Le retour de la vérité ne rend pas plus prédictible le token global aux deux dates. À contexte égal, il aide légèrement en 2021 (+0,822 point, soit trois tokens), aucun gain en 2020. Substituer la direction du mode au sens marginal donne 38 corrections et 61 nouvelles erreurs en 2020, puis 34/37 en 2021 pour ce bras. L’oracle qui inverse *seulement quand les réponses prouvent que le mode a raison* atteint 67,797/65,113 %. Ce plafond indique que les modes et TWIN se trompent à des moments différents, mais aucun arbitre prospectif n’est démontré; il n’est pas à confondre avec l’autre oracle, les scores H1 ou un 60 % atteint.

366 puis 365 jours, marqueur UTC passé, contrôle de mutation future passé, aucun accès à la réserve. Même protocole que [H1](../20261216_valid_h1_token_modal_misroute/REPORT.md), deux seuils d'amplitude formés sur TRAIN J+1 (environ 1,07 % et 3,32 % en rendement logarithmique absolu). En production expérimentale conserver deux scores distincts, direction marginale et token joint. `PYTHONPATH=. python check.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
