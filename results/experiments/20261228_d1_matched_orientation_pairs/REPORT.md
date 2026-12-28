# Orientation J+1 par paires de contextes opposés

48 ajustements / rejeux, 649 tables synthétiques, deux replays JS identiques. CSV D1 Bitstamp épinglé, empreinte vérifiée, 2012–21 seulement. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

| DEV | Jours | LAST | PAIR2 | SUBSET2 | PAIR2-PHASE1 | SUBSET-PH1 | ADJACENT | PAIR7 | SUBSET7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,941 | 55,941 | 44,059 | 44,059 | 55,941 | 44,059 | 44,059 |
| 2016 | 366 | 53,068 | 53,068 | 53,068 | 46,932 | 46,932 | 53,068 | 53,068 | 53,068 |
| 2017 | 365 | 46,597 | 46,597 | 46,597 | 53,403 | 53,403 | 46,597 | 46,597 | 46,597 |
| 2018 | 365 | 55,632 | 55,632 | 55,632 | 44,368 | 44,368 | 55,632 | 55,632 | 55,632 |
| 2019 | 365 | 51,005 | 51,005 | 51,005 | 48,995 | 48,995 | 51,005 | 51,005 | 51,005 |
| 2020–21 | 731 | 57,362 | 57,362 | 57,362 | 42,638 | 42,638 | 57,362 | 57,362 | 57,362 |

PAIR2 améliore nominalement 2015 (borne +3,164 points) en inversant les 365 décisions de LAST, puis reproduit exactement LAST dans les cinq autres fenêtres. PAIR2-PHASE1 inverse les décisions dans cinq fenêtres sur six, notamment 2017 avec gain descriptif, mais 2020/21 42,638 % contre 57,362 %, borne −21,026 points. Ce changement dépend de la phase de sélection, pas d'une règle de marché démontrée. En dernier TRAIN, PAIR2 a 94 votes inverses, 174 neutres et 78 persistants ; phase1 101/164/104. PAIR7 reproduit LAST partout. Les trois contrôles SUBSET ont exactement les mêmes directions que leur PAIR dans les six fenêtres : même nombre de contextes x de chaque classe, donc signe d'association de la table 2×2 et différence des réponses appariées coïncident (contrôle synthétique exhaustif). Les paires ne créent pas un estimateur directionnel distinct du même sous-échantillon.

## Le témoin adjacent est mécaniquement biaisé

Pour deux origines adjacentes, la cible y_t est exactement le contexte x_{t+1}. Sélectionner des x opposés fixe cette cible du premier. Si x_t=1 et x_{t+1}=0, alors y_t=0, donc y_up−y_down=−y_{t+1}≤0. Si x_t=0 et x_{t+1}=1, alors y_t=1, et y_up−y_down=y_{t+1}−1≤0. Le vote de persistance positif est impossible, même sans signal. Il n'y en a effectivement aucun dans les six TRAIN. Ce contrôle ne peut valider une orientation de marché. Espacer d'au moins deux origines évite cette identité, mais ne rend pas les rendements statistiquement indépendants. Ce diagnostic est la raison de ne jamais traiter une paire adjacente sélectionnée comme preuve.

Les comparaisons portent sur des DEV réemployés ; pas de TWIN apparié, ne pas sélectionner a posteriori le meilleur décalage. Aucun score probabiliste calibré déduit des votes, aucun prix brut, poids ni prédiction individuelle publié. Aucune promotion, réserve fermée.
