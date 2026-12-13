# J+1 : la chronologie des prévisions horaires ne dépasse pas TWIN

Sur **731 jours 2020–21**, **729** ont les 24 anciennes prévisions CUT requises. TWIN est conservé sur les deux fenêtres incomplètes ; ajustement sur **1 093** origines 2017–19.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN local | **56,317 %** | 0,246579 |
| Profil des marges horaires | 52,756 % | **0,246516** |
| Profil + écart chronologique | 53,507 % | 0,246520 |
| Profil + ordre pairs/impairs | 53,357 % | 0,246887 |

La chronologie gagne **+0,751 point** contre le profil (IC apparié [0,016 ; 1,586] point), mais seulement **+0,150** contre la permutation (IC [−1,322 ; 1,657]). Le canal réel cause **70 réparations et 91 nouvelles erreurs** face à TWIN. La légère différence de Brier n'implique pas que les décisions s'améliorent. Ne pas promouvoir.

Deux exécutions identiques, sentinelle minuit UTC et remplacement des marges futures sans effet vérifiés. Les marges horaires sont d'anciennes prévisions, pas leurs labels ; CUT et TWIN ne sont pas deux sources externes indépendantes. La référence globale reste TWIN 54,521 %, distincte de ce lot. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <CUT.npz> <TWIN.npz>`.
