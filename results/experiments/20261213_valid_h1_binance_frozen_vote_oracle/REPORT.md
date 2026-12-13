# VALID · Avant un nouveau routeur, compter les bonnes corrections distinctes

Les votes des **15 bras** sont reproduits sans fit et vérifiés par classe, contre les métriques publiées. Cohorte commune : **8 708 heures** (4 297 baisses, 4 411 hausses), CUT **53,750 %**. Un routeur qui connaît le futur et ne choisit que parmi ces votes et CUT aurait les plafonds suivants :

| Ensemble gelé | Réparations comptées avec doublons | Erreurs distinctes réparables | Plafond |
|---|---:|---:|---:|
| Deux bras principaux, ETHBTC/PAXG séparés | 8 | 8 | 53,841 % |
| Six bras numériques des deux flux seuls | 150 | 109 | 55,001 % |
| Idem + deux versions discrètes | 301 | 202 | 56,069 % |
| Idem + cinq bras croisant les deux flux | 1 052 | 583 | 60,445 % |
| Idem + deux témoins prix seul | 1 446 | 676 | 61,512 % |

L'addition naïve des six bras aurait estimé **55,473 %** au lieu de **55,001 %**, et celle des huit **57,207 %** au lieu de **56,069 %**. **Ne pas réentraîner un routeur limité aux huit votes seuls dans le but d'atteindre 60 % : il n'existe pas de solution dans ce jeu de décisions.** Les treize bras de flux croisés permettent juste de dépasser 60 % théoriquement, mais exigeraient de saisir **environ 93 %** de la masse d'erreurs réparable **sans en créer aucune**. On ne connaît aucun sélecteur causal approchant ce niveau. L'ajout des témoins prix ne rend pas le plafond prédictif.

Comparaison sur une seule cohorte exploratoire commune, pas réexécution de calendriers indépendants, et pas de conclusion contre un nouveau signal ou contre de nouveaux votes. Aucune réserve ni sortie individuelle ; deux relectures CPU identiques. Reproduction : `python run.py dossier_ETHBTC dossier_PAXG archive_CUT.npz métriques_ETHBTC.json métriques_PAXG.json métriques_croisées.json`, avec les trois JSON épinglés dans le [protocole](PROTOCOL.md). [Code](run.py) · [Métriques](metrics.json).