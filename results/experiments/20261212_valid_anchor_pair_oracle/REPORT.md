# VALID — Les versions censurées réparent des erreurs que les modèles complets laissent passer

| Horizon | Cas | Complet | Censuré | Désaccord | Oracle apparié | Gain oracle vs complet, IC 95 % par mois |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 43 800 | 55,714 % | 54,340 % | 10 482 (23,93 %) | **66,995 %** | +11,281 pp [10,929 ; 11,654] |
| J+1 | 1 826 | 54,521 % | 51,174 % | 429 (23,49 %) | **64,573 %** | +10,052 pp [8,785 ; 11,329] |

**Aucun nouveau score prédictif** : l’oracle connaît le bon signe. Ce contrôle élargit l’analyse de complémentarité à des versions du benchmark volontairement privées de la clôture récente ; sa paire n’est pas le portefeuille de 11 candidats du diagnostic initial. À H+1, 4 940 erreurs du modèle complet sont réparées par la version courte (2 419 non-hausses et 2 521 hausses), mais celle-ci détruit aussi 5 542 décisions correctes. À J+1, elle en répare 187 (64 non-hausses et 123 hausses), avec 242 dégradations. Intersection des succès : 43,059 % H+1 et 41,122 % J+1 de BA.

Atteindre 60 % demanderait de capturer **38 % de la marge brute** de cet oracle à H+1 et **55 % à J+1**, en net après erreurs ajoutées et pondération des classes. Cela ne veut pas dire que ce pourcentage des cas est sélectionnable. Oracle annuel 63,81–69,13 % H+1, 58,42–68,28 % J+1 : en 2018, même un sélecteur parfait entre ces deux sorties ne suffit pas à J+1. Une vraie question scientifique devient : *quel observable à l’origine distingue désaccord réparateur et désaccord dommageable ?* Le dernier [contrôle causal D1](../20261212_d1_anchor_origin_strata/REPORT.md) ne valide pas l’écart de clôture comme sélecteur, et aucun routage n’est promu ici.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis la racine des archives de prévision pré-2022, avec [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté. Vérification SHA et égalité stricte des quatre colonnes communes CUT dans le code. L’IC apparié décrit cette cohorte, pas l’existence d’un sélecteur sur un lot indépendant. Voir [protocole](PROTOCOL.md).
