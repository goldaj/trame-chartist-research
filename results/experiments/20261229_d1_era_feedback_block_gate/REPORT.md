# Porte de feedback sur trois blocs consécutifs · J+1

Protocole avant fit ; deux replays identiques sur historique borné au 31 décembre 2021, empreinte vérifiée, 125 fixtures synthétiques et 116 préfixes des features. Décodeurs d'époque figés ; un modèle doit faire mieux que LAST sur 90 jours disponibles et sur chacun des trois blocs de 30 jours pour être activé. GATE-2/1 ablations sur nombre de blocs positifs, délai 30 j, inversion ciblée sur masque identique et décodeur COUNT du dernier TRAIN sur même masque. Aucune hypothèse de significativité individuelle du filtre ; c'est un critère d'éligibilité préfixé.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST-FULL | 44.059 | 46.932 | 53.403 | 55.632 | 48.995 | 57.362 |
| COUNT-FULL | 55.274 | 54.954 | 49.180 | 51.347 | 50.239 | 52.992 |
| BEST90 | 53.029 | 53.068 | 51.912 | 52.601 | 52.119 | 54.209 |
| WORST90 | 45.787 | 49.496 | 48.993 | 51.969 | 48.313 | 46.370 |
| GATE-3 | 50.505 | 51.053 | 52.773 | 53.998 | 54.296 | 56.436 |
| GATE-2 | 52.464 | 53.626 | 51.236 | 51.805 | 53.747 | 53.856 |
| GATE-1 | 52.464 | 53.068 | 52.035 | 52.601 | 52.119 | 53.682 |
| GATE-3-LAG30 | 47.663 | 49.551 | 53.909 | 52.859 | 51.420 | 56.084 |
| GATE-3-ANTI | 44.842 | 46.914 | 49.441 | 54.546 | 49.294 | 56.060 |
| GATE-3-RECENT | 52.947 | 51.612 | 50.193 | 55.621 | 52.983 | 56.862 |

**Support :** GATE-3 activations 262/259/81/24/172/51, changements effectifs 150/185/56/20/155/32. 2020–21 GATE-3 56,436 % (13 réparations/19 dommages) vs LAST 57,362 %, borne inférieure −2,228 pp. 51/731 actives mais 32 modifications. Il fait mieux descriptivement que BEST90 54,209 %, GATE-2 53,856 % et GATE-1 53,682 %, mais pas de gain robuste vs BEST (borne −0,072 pp), délai 56,084 (−1,197), inverse 56,060 (−1,251) ou RECENT même masque 56,862 (−1,468). 2019 GATE-3 54,296 vs LAST 48,995, 87R68D, borne −0,311 pp vs LAST ; RECENT sur le même masque 52,983 a même une borne +0,579 vs LAST mais tous les autres contrôles ne sont pas positifs. 2015 GATE-3 50,505 sous COUNT 55,274. Aucun gain transporté.

La stabilité passée des trois blocs réduit l'exposition à un mauvais routeur sans résoudre le choix de régime. Le signal est surtout un masque, dont une partie ne change pas la décision. Il faut distinguer robustesse relative à un routeur perdant et dépassement de LAST. Pas de nouveau seuil sur ces fenêtres ; réserve fermée, aucune promotion.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json)
