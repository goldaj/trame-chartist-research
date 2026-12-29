# J1 — Sélection CAL d'un partenaire par enveloppe de correction

**Négatif pour la prédiction, utile pour le diagnostic.** Le choix de la paire au plafond CAL maximal et le choix à l'excès de diversité conditionnel maximal sont identiques dans les six fenêtres. Le plafond de la paire sélectionnée est plus élevé que COUNT8 sur deux fenêtres, mais le routage est moins bon ou incertain. Un plafond supérieur à 60 % n'implique pas que l'information nécessaire pour choisir soit disponible.

[Protocole préenregistré](PROTOCOL.md), commit 7e86ea166dd7234ba062fa0256e568e3204379a3. Données et partitions inchangées, pas de réserve 2022–26. Exécution de run.js par le moteur JS du Dot, synchrone et sans parallélisme : 1,007 s puis 1,066 s, résultats JSON strictement égaux. 16 fixtures de table par classe et 116 contrôles de préfixe. 12/12 BA LAST/COUNT8 concordantes avec le [parent](../20261229_d1_disagreement_feedback_clock/REPORT.md), tolérance 1e-12. Contrôle du hash et de la grille UTC inclus.

## Résultat apparié (% de BA / plafond, borne en points)

| TEST | n | Oracle CAL fixe | Oracle CAL choisi | Oracle TEST fixe | Oracle TEST choisi | FIXED | MAX-ORACLE | Borne vs FIXED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 78,030 | 78,030 (COUNT8) | 82,481 | 82,481 | 55,274 | 55,274 | 0,000 |
| 2016 | 366 | 84,343 | 84,343 (COUNT8) | 80,055 | 80,055 | 54,954 | 54,954 | 0,000 |
| 2017 | 365 | 81,960 | 81,960 (COUNT8) | 80,296 | 80,296 | 49,180 | 49,180 | 0,000 |
| 2018 | 365 | 68,883 | 75,749 (LAG7) | 66,458 | 80,019 | 51,347 | 53,397 | -5,405 |
| 2019 | 365 | 82,012 | 82,012 (COUNT8) | 81,052 | 81,052 | 50,239 | 50,239 | 0,000 |
| 2020–21 | 731 | 64,667 | 80,372 (LAG7) | 71,001 | 78,633 | 57,362 | 48,279 | -14,025 |

MAX-EXCESS reproduit exactement MAX-ORACLE. MAX-BA choisit ACTIVITY en 2018 (53,323 %, borne −3,500 pp vs FIXED), RANGE en 2019 (52,168 %, borne −3,073 pp vs FIXED) et LAG7 en 2020–21. En 2015–2017, tous choisissent COUNT8. En 2020–21 : LAG7 porte le plafond de 71,001 à 78,633 %, mais son résultat causal est **48,279 % contre 57,362 % pour FIXED = LAST**, 158 réparations et 218 dommages (borne −14,025 pp). En 2018, LAG7 53,397 % vs FIXED 51,347 %, borne −5,405 pp, sous LAST 55,632 %. Les gains de 2015/2016 vs LAST sont déjà ceux du témoin COUNT8, pas une innovation. Aucun routage n'atteint 60 % ni n'a une borne strictement positive vs FIXED.

Les tables d'erreurs par classe de metrics.json permettent de reproduire les plafonds : la classe est pondérée également, et l'excès enlève le recouvrement attendu sous indépendance conditionnelle. Ce dernier critère n'est pas une p-valeur et ne prouve pas une information exploitable. Certains experts, notamment BODY, ont les mêmes décisions que LAST sur plusieurs cohortes malgré des alphabets distincts. Aucune sélection à partir des TEST ni retune. Les scores TWIN gelés ne sont pas un vecteur apparié disponible ; tous les témoins sont locaux.

**Comptage :** 54 scores experts TEST (dont 12 reproductions parent), 24 scores routeurs TEST, 48 plafonds TEST (8 donneurs × 6 fenêtres), soit 126 scores/plafonds (les 54 scores et 48 plafonds CAL sont diagnostics de sélection, non ajoutés au compteur). Le second replay est un contrôle déterministe et n'ajoute pas de lot. Les huit experts alternatifs ne constituent pas huit sources indépendantes : même OHLCV. Pour la suite, appliquer les plafonds CAL comme filtre d'incapacité, pas comme objectif d'optimisation ; rechercher des experts réellement complémentaires. Aucun poids, prix brut, prédiction individuelle ni fichier de réserve publié. Aucun résultat confirmatoire ou de rendement financier.
