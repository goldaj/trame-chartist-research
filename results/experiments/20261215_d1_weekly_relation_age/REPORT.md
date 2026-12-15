# J+1 — Le produit des signes jour/semaine ne bat pas TWIN

Une relation conjointe peut être informative alors que ses champs séparés ne le sont pas. Cette fois, la [fixture](../20261215_gram_cross_scale_relation_age/REPORT.md) a été rejouée sur BTC par un modèle minimal : signe du dernier jour, signe du dernier intervalle hebdomadaire fermé, âge, puis produit de ces deux signes avec ou sans garde. Le lundi, le bloc hebdomadaire se termine le dimanche à 00 h UTC pour ne pas inclure le mouvement du jour. Tous les bras reçoivent les mêmes fins d’intervalles attestées.

| Période | Jours évalués | TWIN | Marges seules | Produit tous âges | Produit âge ≤ 1 j |
|---|---:|---:|---:|---:|---:|
| 2018–19 | 730 | 51,32 % | 45,43 % | 45,78 % | 45,26 % |
| 2020–21 | 731 | 56,32 % | 52,37 % | 52,37 % | 52,77 % |

Précision équilibrée. La garde rend 209 cas actifs sur chaque période. Par rapport aux marges, elle perd 0,16 point en 2018–19 puis gagne 0,40 point en 2020–21, avec des intervalles mensuels qui comprennent zéro. Le Brier de la variante gardée est moins bon que celui des marges sur les deux lots. La précision équilibrée reste sous TWIN, qui n’est pas modifié.

C’est un témoin négatif pour ces deux signes d’un même marché, pas pour toutes les relations multi-échelles ou inter-marchés. Les deux jours admis sont essentiellement un choix d’âge de calendrier et non un audit de la réception des données. Ne pas élargir le masque ou choisir un nouvel âge sur les mêmes résultats. Aucun accès à la réserve ni usage financier. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
