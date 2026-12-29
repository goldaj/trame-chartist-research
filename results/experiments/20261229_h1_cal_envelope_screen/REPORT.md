# Écran CAL des enveloppes H1

Protocole préenregistré au commit `09c10e7783245f627bba6888b331e2dac0e398c9`. 16/16 SHA natifs, 4/4 BA historiques LAST et COUNT8 reproduites exactement, 256 fixtures de mots, 364 contrôles de préfixe, deux exécutions identiques (1,507 s et 1,096 s, SHA-256 JSON brut `44c4767f3bbfadcac0abedc4c0327571fd68ef8102e919cf78f37846f23680fb`). TRAIN 4 215, CAL 4 416, TEST 1 335 + 1 335, uniquement avant 2022. Commande : `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. Temps UTC et labels identiques au parent.

## Sélection CAL uniquement

|Donneur|BA %|Oracle paire %|Excès vs union indépendante conditionnelle (pp)|Désaccords|Réparations|Dégradations|
|---|---:|---:|---:|---:|---:|---:|
|COUNT8|56,205|56,296|-24,544|6|2|4|
|LAG7|56,250|56,250|-24,609|0|0|0|
|CLOSELOC|56,200|67,548|-13,292|1000|499|501|
|BODY|56,521|58,265|-22,714|166|89|77|
|GAP|50,854|78,448|-0,041|2199|980|1219|
|WICK|49,228|80,775|2,986|2476|1083|1393|
|ACTIVITY|49,694|77,869|-0,103|2199|954|1245|
|RANGE|49,834|77,612|-0,432|2170|943|1227|

MAX-BA = BODY ; MAX-ORACLE = MAX-EXCESS = WICK ; FIXED = LAST. LAG7 est exactement LAST en décisions. Union CAL 97,376 % : plafond à labels connus, pas une prévision. Les 166 désaccords BODY et 2 476 WICK ouvrent de la capacité, contrairement à COUNT8 (6).

## Résultats exploratoires, jamais utilisés pour sélectionner

|Méthode|BA août-sept %|Borne différence vs LAST (pp)|BA nov-déc %|Borne différence vs LAST (pp)|
|---|---:|---:|---:|---:|
|LAST|54,954|0,000|57,019|0,000|
|COUNT8|55,268|0,078|57,022|-0,149|
|LAG7|54,954|0,000|57,019|0,000|
|CLOSELOC|53,809|-3,049|57,075|-1,344|
|BODY|54,388|-1,610|56,814|-1,230|
|GAP|51,404|-6,687|49,060|-10,904|
|WICK|51,960|-6,522|49,755|-10,479|
|ACTIVITY|49,941|-8,080|49,798|-10,530|
|RANGE|50,298|-7,676|49,198|-10,488|
|MAX-BA|54,388|-1,610|56,814|-1,230|
|MAX-ORACLE|51,960|-6,522|49,755|-10,479|
|MAX-EXCESS|51,960|-6,522|49,755|-10,479|
|FIXED|54,954|0,000|57,019|0,000|

|Paire avec LAST|Oracle août-sept %|Réparations/dégradations|Oracle nov-déc %|Réparations/dégradations|
|---|---:|---:|---:|---:|
|COUNT8|55,268|4/0|57,096|1/1|
|LAG7|54,954|0/0|57,019|0/0|
|CLOSELOC|64,563|128/144|66,466|126/125|
|BODY|57,756|37/46|60,174|42/45|
|GAP|77,325|297/350|78,613|287/396|
|WICK|80,101|337/374|78,756|290/387|
|ACTIVITY|77,730|299/377|78,557|286/386|
|RANGE|77,297|298/362|79,405|298/404|

L'union du panel atteint 97,454 / 97,636 % a posteriori avec huit vecteurs distincts parmi neuf têtes ; multiplicité élevée, non prédictive. WICK dispose de plafonds 80,101 / 78,756 % mais ses décisions propres chutent à 51,960 / 49,755 %, bornes appariées −6,522 / −10,479 pp. BODY plafonne à 57,756 % dans le premier lot malgré les réponses connues, puis 60,174 % dans le second ; aucun routeur de cette paire ne peut atteindre 60 % dans les deux. CLOSELOC et WICK donnent un nombre substantiel de réparations potentielles, mais aussi des dégradations. L'excès conditionnel n'est qu'un diagnostic, pas une validation d'indépendance ni de causalité prédictive. EXPLOITABLE : aucun bras testé ne transporte un gain robuste dans les deux fenêtres. Prochaine hypothèse distincte : sélection **à l'intérieur** d'un ensemble de désaccords à capacité suffisante, sur CAL seul, avec témoins temporels et négatifs, sans réutiliser les TEST pour choisir. Aucune promotion ni ouverture de réserve.

26 scores TEST dont quatre parités parent, 16 plafonds de paires et deux unions du panel, soit 44 évaluations/diagnostics du lot. Les doublons sont explicités, pas de 26 solutions indépendantes. Les tableaux et `METRICS.json` sont agrégés ; pas de prix, de poids ni de décisions individuelles. CUT historique gelé 55,308 % indicatif uniquement, non reproduit sur les origines exactes. 
