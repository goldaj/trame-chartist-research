# H1 · Garde à deux moitiés des désaccords CAL

Préenregistrement `4de83f93b03d6f59dbf5e183ffddd2625a880359`. 16/16 SHA natifs, 18/18 BA et 16/16 oracles du parent H1 reproduits exactement. 8 447 fixtures (256 mots +8 191 listes), 364 préfixes, deux replays identiques 3,464 et 3,104 s, SHA-256 JSON brut `7676c8af137b5e7f953214670803e57b6f12dd5dfe2a13afcac62169f95a2a0c`. TRAIN4215, CAL4416, TEST1335+1335. Reproduction : `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. Aucun prix/poids/choix individuel diffusé.

## CAL (avant toute évaluation TEST)

|Donneur|Désaccords LAST=0/1|GLOBAL états|POOL états|CHRON|MATCH|INVERSE|
|---|---:|---:|---:|---:|---:|---:|
|COUNT8|6/0|0|0|0|0|0|
|LAG7|0/0|0|0|0|0|0|
|CLOSELOC|440/560|0|1|0|0|0|
|BODY|69/97|2|2|1|0|0|
|GAP|1298/901|0|0|0|0|2|
|WICK|1211/1265|0|0|0|0|2|
|ACTIVITY|1513/686|0|0|0|0|2|
|RANGE|1273/897|0|0|0|0|2|

LAG7 exact LAST ; COUNT8 garde12 impossible. Les listes CHRON et MATCH ont les mêmes tailles. GAP/WICK/ACTIVITY/RANGE ont des capacités théoriques mais deux sous-cohortes négatives dans chaque état : INVERSE seul est actif et exacte tête donneuse. BODY seul a un état CHRON positif, aucun MATCH positif. CLOSELOC POOL autorise uniquement LAST=0 ; les contrôles CHRON et MATCH le refusent.

## TEST historique

|Lot|Donneur|LAST %|GLOBAL %|POOL %|CHRON %|MATCH %|INVERSE %|Borne CHRON vs LAST (pp)|vs POOL (pp)|vs MATCH (pp)|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|2019AugSep|COUNT8|54,954|54,954|54,954|54,954|54,954|54,954|0,000|0,000|0,000|
|2019AugSep|LAG7|54,954|54,954|54,954|54,954|54,954|54,954|0,000|0,000|0,000|
|2019AugSep|CLOSELOC|54,954|54,954|54,263|54,954|54,954|54,954|0,000|-0,636|0,000|
|2019AugSep|BODY|54,954|54,388|54,388|55,162|54,954|54,954|-0,394|-0,146|-0,394|
|2019AugSep|GAP|54,954|54,954|54,954|54,954|54,954|51,404|0,000|0,000|0,000|
|2019AugSep|WICK|54,954|54,954|54,954|54,954|54,954|51,960|0,000|0,000|0,000|
|2019AugSep|ACTIVITY|54,954|54,954|54,954|54,954|54,954|49,941|0,000|0,000|0,000|
|2019AugSep|RANGE|54,954|54,954|54,954|54,954|54,954|50,298|0,000|0,000|0,000|
|2019NovDec|COUNT8|57,019|57,019|57,019|57,019|57,019|57,019|0,000|0,000|0,000|
|2019NovDec|LAG7|57,019|57,019|57,019|57,019|57,019|57,019|0,000|0,000|0,000|
|2019NovDec|CLOSELOC|57,019|57,019|58,071|57,019|57,019|57,019|0,000|-2,253|0,000|
|2019NovDec|BODY|57,019|56,814|56,814|56,973|57,019|57,019|-0,775|-0,635|-0,775|
|2019NovDec|GAP|57,019|57,019|57,019|57,019|57,019|49,060|0,000|0,000|0,000|
|2019NovDec|WICK|57,019|57,019|57,019|57,019|57,019|49,755|0,000|0,000|0,000|
|2019NovDec|ACTIVITY|57,019|57,019|57,019|57,019|57,019|49,798|0,000|0,000|0,000|
|2019NovDec|RANGE|57,019|57,019|57,019|57,019|57,019|49,198|0,000|0,000|0,000|

Sur 16 paires-fenêtres, CHRON actif 2, POOL 4, MATCH 0. CHRON modifie réellement 370 choix vs POOL sur quatre paires-fenêtres, 62 vs MATCH sur deux. BODY CHRON 55,162 / 56,973 % vs LAST 54,954 / 57,019 %, 15R11D et18R18D (bornes −0,394 et−0,775 pp). CLOSELOC POOL récent 58,071 % vs LAST 57,019 % (65R53D, borne +0,00449 pp), mais borne −0,052 pp vs donneur et premier lot 54,263 % (64R80D, borne−2,097 pp). Pas de transport ; CHRON exact LAST pour CLOSELOC, 118 choix retirés dans le lot récent. Aucun CHRON à borne positive face aux quatre témoins. INVERSE ne confirme aucun gain, même si les oracles des donneurs étaient élevés.

98 scores de modèles dont18 reprises,16 plafonds diagnostiques, soit114 évaluations du lot. Les doublons sont visibles, pas 98 modèles indépendants. Les plafonds ne sont pas des décisions causales. Ne pas retuner les scissions, chercher un nouvel état informatif sur les désaccords. CUT historique55,308 % descriptif seulement ; aucune promotion, aucun accès à la réserve 2022–26.

## Complément : plafond exact des quatre arbitres statiques CLOSELOC

Diagnostic dérivé des agrégats publiés, sans aucun fit ni accès aux données. Dans chaque désaccord, une règle statique dont le seul état est le signe de LAST a quatre possibilités : aucune substitution (LAST), substitution si LAST=0 (POOL), substitution si LAST=1, substitution toujours (CLOSELOC). Les deux masques sont disjoints et BA est linéaire en corrections à dénominateurs de classes fixes. Ainsi BA(flip1) = BA(LAST)+BA(CLOSELOC)−BA(POOL), à précision numérique près.

|Lot|LAST %|POOL LAST=0 %|LAST=1 %|CLOSELOC %|Maximum des quatre %|Oracle par cas %|
|---|---:|---:|---:|---:|---:|---:|
|2019AugSep|54,954|54,263|54,500|53,809|54,954|64,563|
|2019NovDec|57,019|58,071|56,023|57,075|58,071|66,466|

Même avec sélection a posteriori différente par lot, cette classe entière plafonne sous 60 %. L'oracle par cas plus élevé montre que l'information requise doit distinguer réparations et dégradations **au sein** d'une direction de LAST, pas simplement régler le poids global d'une direction. Ce sont des bornes historiques et non des prévisions supplémentaires. Aucun score de modèle ni nouvelle simulation ajouté.
