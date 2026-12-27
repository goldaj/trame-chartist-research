# Surprise de dépendance du token monde H+1

[Protocole](PROTOCOL.md) épinglé `05236adaf8c4df162ad8af46e4ca0ad51659fcff`. 1348 TRAIN,1443 TEST (716/727 mensuels), 21 ajustements, deux sorties identiques (SHA-256 `4047271757334e5c79eb222b4befa16a249dd296850dba04de62bb8a1a6a90c4`). 12 archives natives Bitstamp BTC/LTC/ETH 2019, hashes contrôlés. Codeur séquentiel : à réception du token observé, calcule sa surprise avec seules transitions antérieures, puis met à jour ; seuil des30 surprises antérieures, aucune réponse future incluse. Fixture mutation de suffixe synthétique identique sur préfixe, identité de log-loss, IPF max26 cycles/erreur9,998e−11. Aucun prix brut ni réserve.

| Actif | LAST | JOINT | MARG | DEP | BOTH | LAG | STATE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,250 | 57,250 | 57,250 | 57,250 | 57,250 | 57,250 | 57,250 |
| LTC | 53,583 | 53,583 | 53,583 | 53,583 | 53,487 | 53,583 | 53,583 |
| ETH | 55,174 | 55,174 | 55,174 | 55,174 | 55,174 | 55,174 | 55,174 |

BA en %. **La surprise de dépendance est réellement distincte** : 915/1443 états DEP/MARG discordants,798/1443 DEP/LAG,725 DEP haute. NLL moyenne token1,70456, somme NLL marges2,06295, différence−0,35839 (seulement une décomposition de loss). Pourtant 20 des21 bras (dont trois LAST) ont exactement les mêmes directions que leur LAST. Toutes les variantes BTC et ETH inchangées. LTC BOTH seule change262 décisions,129 réparations/133 dommages, BA53,487 % contre53,583 %, borne−1,618 pp. Le codeur joint amélioré ne fournit pas de signal directionnel supplémentaire via sa surprise observée. La distinction statistique du token et la bascule utile d'un décodeur restent deux objectifs séparés. Pas de retune des seuils, aucune promotion, CUT non apparié, recherche individuelle non commerciale.

[Code](runner.py) · [Métriques](METRICS.json).