# H+1 — Le désaccord du funding ETH/BTC ne stabilise pas le vote

| Précision directionnelle équilibrée | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote non filtré | 56,486 % | 53,755 % |
| Vote si ETH/BTC de signes opposés | 56,842 % | 53,720 % |
| Signe opposé à l’échéance précédente | 56,767 % | 53,743 % |
| BTC funding seul négatif | 56,726 % | 53,766 % |

Le filtre nominal (clé `vix` héritée du wrapper de comparaison) gagne **0,012 point** sur CUT en 2020 [−0,126 ; +0,155] puis perd **0,087 point** en 2021 [−0,459 ; +0,201]. Le Brier est plus mauvais que celui de CUT les deux années. 58 réparations/57 dégâts, puis 47/55. Les 1 208 et 584 origines autorisées correspondent à seulement 151 et 73 échéances divergentes ; 1 095 et 1 096 échéances de la source présentes au total. Ne pas traiter les heures d’une même échéance comme de nouvelles annonces. Aucune généralisation confirmée.

Rejeu `PYTHONPATH=. python check.py entrelacs.py chiral.py phase.py parent.py loader.py racine_trame`. Cohorte et modèles du [menu gelé](../20261216_valid_h1_shape_menu_oracle/REPORT.md), archives et empreintes de `research/s3r_exotic/carrywedge_h1_245.py` (SHA-256 `befa56b087978f4daa9d88c7887313ca258e959b15ba0ed2544c60da047c358b`). Vérification des deux échéances à horloge nominale exacte, puis une heure conservatrice avant utilisation ; sans mesure de la réception historique. Aucun fit ni réserve.
