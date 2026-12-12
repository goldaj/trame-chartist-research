# VALID · La vraie interaction de Pareto ne fait pas mieux que les marges

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Collision synthétique](../20261212_gram_pareto_marginal_alias/REPORT.md). **1 095 mêmes jours** de suivi UTC 2019–2021, 723 jours TRAIN. Au moins une chaîne stricte de trois dans 665 jours, mais son ajout ne change que **11 décisions** par rapport au témoin avec marges, densité et égalités.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées vs témoin marginal |
|---|---:|---:|---:|
| TWIN | 55,062 % | 0,247472 | 31 / 31 |
| Marges et densité | 55,010 % | 0,247681 | – |
| Avec chaînes strictes | 54,715 % | 0,247656 | 4 / 7 |
| Avec chaînes de la veille | 54,984 % | 0,247679 | 9 / 9 |

Écart de la chaîne actuelle : −0,295 point face aux marges, IC mensuel [−0,944 ; +0,354]. Le signal distinct en représentation n'apporte pas de gain de direction ; pas de promotion. Vérification UTC et non-fuite par perturbation des labels de suivi. Aucun ordre ni accès à la réserve ; aucun prix ou choix par origine publié. Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_d1_pareto_chains/check.py`.
