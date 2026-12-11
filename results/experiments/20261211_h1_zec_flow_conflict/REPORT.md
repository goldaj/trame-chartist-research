# H+1 · Le flux d’achats ZEC en désaccord avec son prix ne dépasse pas CUT

Sur **15 988 heures appariées**, 5 547 présentent un corps et un flux ZEC de sens opposés. Forcer le vote du flux sur ce masque donne **53,802 %** de précision équilibrée, sous **55,235 % CUT**. Le signe du corps sur le même masque obtient **52,908 %** et le flux retardé de trois heures **53,435 %**. Le flux frais modifie 2 511 décisions : **1 140 réparations et 1 371 erreurs nouvelles**.

| Lot | CUT | Flux ZEC frais |
|---|---:|---:|
| 2020, 8 718 h | 56,803 % | 54,958 % |
| Jan.–oct. 2021, 7 270 h | 53,364 % | 52,426 % |
| 43 800 origines, CUT par défaut ailleurs | 55,714 % | 55,192 % |

Le flux explore des décisions différentes du simple vote de prix 2 h/6 h, mais ne justifie pas une révision systématique de CUT. Ne pas réoptimiser cette règle sur ces périodes. Vérification des SHA, contrôles exacts du signe à partir des volumes en devise de cotation, temps de clôture et cible recoupés, deux exécutions identiques. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Aucun fit ni conséquence en production.
