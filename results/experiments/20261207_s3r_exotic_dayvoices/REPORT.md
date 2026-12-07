# H1-437 · DAYVOICES : le comité quotidien ne relève pas la prévision horaire

Inverse de [D1-352](../20261207_s3r_d1_hourvoices/REPORT.md). Les 40 candidats journaliers gardent leurs empreintes ; leur prévision pour la journée UTC en cours n’est utilisée qu’à partir de deux heures après émission. Jamais de résultat quotidien à venir ni de prolongation dans une autre journée. **1 767** prévisions quotidiennes distinctes alimentent **38 831** heures ajustables ; il ne s’agit pas de 38 831 nouvelles observations indépendantes du contexte D1. Sens prévu du jour et mouvement déjà réalisé s’opposent sur **17 993** heures ajustables.

| Bras (43 800 origines) | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Prix du jour, sans comité | 55,736 % | 0,245621 |
| Ajout simple de la prévision du jour | 55,743 % | 0,245618 |
| Interaction avec le comité de la semaine précédente | 55,734 % | 0,245618 |
| Interaction avec le comité courant | 55,734 % | 0,245617 |

Le vrai comité avec interactions modifie 230 décisions ; effet **+0,020 point** face à CUT (IC [−0,053 ; +0,095] point) et **−0,001 point** face au témoin à une semaine. L’apport des données quotidiennes n’est pas établi au-delà du prix déjà observé. Aucun seuil n’est retouché.

[Code](../../../research/token_grammar/dayvoices_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : délai de deux heures, journée exacte, trous, témoin et futur ; deux exécutions identiques octet pour octet. Réserve fermée.