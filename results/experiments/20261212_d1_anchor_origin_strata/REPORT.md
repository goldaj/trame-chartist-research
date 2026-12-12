# D1 — L’écart de clôture observable ne concentre pas le gain

Sur 1 826 jours pré-2022, TWIN complet bat la version censurée de trois heures de **3,347 points** (IC mensuel descriptif [1,228 ; 5,467]). Les bornes gelées sur 1 826 journées 2012–2016 sont 9,46 / 37,91 / 84,83 points de base logarithmiques.

| Bande | Jours | Changements ex post de signe sous marque médiane | Contribution au gain complet–court | IC mensuel | Témoin retardé 7 jours |
|---|---:|---:|---:|---:|---:|
| ≤ Q50 | 762 | 1 | +1,254 pp | [-0,036 ; +2,533] | +1,517 pp |
| Q50–Q75 | 478 | 19 | +0,008 pp | [-0,854 ; +0,979] | +0,373 pp |
| Q75–Q90 | 355 | 34 | +1,297 pp | [+0,325 ; +2,276] | +0,618 pp |
| > Q90 | 231 | 42 | +0,788 pp | [-0,025 ; +1,619] | +0,839 pp |

Dernière bande : 12,65 % des dates et 23,55 % du gain, sous les 35 % préspécifiés ; contribution positive 4 années sur 5 mais inférieure au témoin à sept jours. Elle repère mieux les dates où l’ancre changerait ensuite le signe descriptif (42 contre 15), pas les corrections apportées par TWIN. En Q50–Q75, 36 réparations contre 17 détériorations côté non-hausse, mais 20 contre 42 côté hausse : agrégée, la règle ne gagne presque rien. La bande Q75–Q90 reste un constat exploratoire, sans sélection rétrospective. La cible, le seuil de décision et la réserve n’ont pas changé.

Reproduction : précontrôle UTC local, puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/check.py` depuis la racine d’archives privées pré-2022. Dépendances publiques à nommer `twin_input.py` ([rejeu TWIN](../20261212_valid_twin_reference_replay/check.py)) et `order_helper.py` ([bootstrap commun](../20261212_d1_signed_order_inversion/order_helper.py)). Empreintes contrôlées dans le code. Voir [protocole](PROTOCOL.md).
