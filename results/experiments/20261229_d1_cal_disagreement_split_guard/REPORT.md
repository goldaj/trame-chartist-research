# Garde de stabilité chronologique des désaccords CAL

Préenregistrement `e258de8133eb4aee1678670a50f7019f3c2c7fa9`. 54/54 BA et 48/48 plafonds de paires du parent reproduits exactement ; 8 207 fixtures (16 parent + 8 191 listes binaires de longueur 0–12), 116 contrôles de préfixe, deux exécutions identiques (4398 et 4425 ms, V8 hébergé). Pour reproduire : `node run.js <CSV-2012-2021-identique-au-parent>`, FNV vérifié, aucune ligne après le 31/12/2021.

Les deux moitiés d'une liste de désaccords sont exactement appariées en effectifs aux deux parités, à permutation du nom de la moitié près. On multiplie la contribution équilibrée omettant 1/2 par N0×N1, donc signe entier exact. Aucun choix selon le TEST et aucune actualisation des têtes. CHRON et MATCH impliquent POOL, ce que les fixtures contrôlent.

## Résultats exploratoires

|Lot|Donneur|LAST %|GLOBAL %|POOL %|CHRON %|MATCH %|INVERSE %|Borne CHRON vs LAST (pp)|vs POOL (pp)|vs MATCH (pp)|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|2015|COUNT8|44,059|55,274|52,162|44,059|52,162|47,171|0,000|-11,920|-11,920|
|2015|LAG7|44,059|44,059|44,059|44,059|44,059|47,794|0,000|0,000|0,000|
|2015|CLOSELOC|44,059|44,059|44,059|44,059|44,059|44,059|0,000|0,000|0,000|
|2015|BODY|44,059|44,059|44,059|44,059|44,059|44,059|0,000|0,000|0,000|
|2015|GAP|44,059|43,375|43,375|43,375|43,375|44,059|-3,225|0,000|0,000|
|2015|WICK|44,059|44,059|46,920|46,920|44,059|45,617|0,251|0,000|0,251|
|2015|ACTIVITY|44,059|50,856|46,448|46,448|46,448|44,059|-1,839|0,000|0,000|
|2015|RANGE|44,059|49,207|49,207|44,059|44,059|44,059|0,000|-8,763|0,000|
|2016|COUNT8|46,932|54,954|54,954|54,954|54,954|46,932|2,702|0,000|0,000|
|2016|LAG7|46,932|46,932|46,932|46,932|46,932|46,932|0,000|0,000|0,000|
|2016|CLOSELOC|46,932|46,364|46,364|46,364|46,364|46,932|-3,624|0,000|0,000|
|2016|BODY|46,932|46,932|46,932|46,932|46,932|46,932|0,000|0,000|0,000|
|2016|GAP|46,932|46,932|46,932|46,932|46,932|48,278|0,000|0,000|0,000|
|2016|WICK|46,932|46,740|46,337|46,337|46,337|46,932|-2,912|0,000|0,000|
|2016|ACTIVITY|46,932|49,707|49,707|49,707|49,707|46,932|-1,435|0,000|0,000|
|2016|RANGE|46,932|47,445|47,445|45,394|45,394|46,932|-4,947|-5,041|0,000|
|2017|COUNT8|53,403|49,180|49,180|49,180|49,180|53,403|-10,027|0,000|0,000|
|2017|LAG7|53,403|51,023|51,023|52,463|52,463|53,403|-4,197|-1,869|0,000|
|2017|CLOSELOC|53,403|49,659|51,305|51,305|51,305|53,403|-4,393|0,000|0,000|
|2017|BODY|53,403|50,215|50,445|50,445|53,403|53,403|-5,850|0,000|-5,850|
|2017|GAP|53,403|48,275|48,275|53,078|53,403|53,403|-3,374|2,404|-3,374|
|2017|WICK|53,403|47,637|50,000|53,403|50,000|53,403|0,000|0,084|0,084|
|2017|ACTIVITY|53,403|52,587|52,587|53,403|53,153|53,403|0,000|-4,658|-2,841|
|2017|RANGE|53,403|50,914|51,702|51,702|51,702|53,403|-3,674|0,000|0,000|
|2018|COUNT8|55,632|51,347|55,843|55,843|55,843|55,632|-2,798|0,000|0,000|
|2018|LAG7|55,632|53,397|53,397|53,397|55,825|55,632|-10,238|0,000|-7,012|
|2018|CLOSELOC|55,632|54,246|54,752|55,632|55,632|55,632|0,000|-0,503|0,000|
|2018|BODY|55,632|55,632|55,632|55,632|55,632|55,632|0,000|0,000|0,000|
|2018|GAP|55,632|51,545|51,545|55,632|51,545|55,632|0,000|1,052|1,052|
|2018|WICK|55,632|51,670|51,670|55,632|55,632|55,632|0,000|0,500|0,000|
|2018|ACTIVITY|55,632|53,323|53,323|53,323|53,323|55,632|-7,374|0,000|0,000|
|2018|RANGE|55,632|53,603|53,603|55,632|56,010|55,632|0,000|-3,207|-3,856|
|2019|COUNT8|48,995|50,239|50,239|51,797|50,239|48,995|-1,336|-2,327|-2,327|
|2019|LAG7|48,995|54,745|54,745|48,576|54,745|48,995|-3,574|-9,803|-9,803|
|2019|CLOSELOC|48,995|50,595|50,595|50,595|51,994|48,995|-3,986|0,000|-3,543|
|2019|BODY|48,995|48,995|48,995|48,995|48,995|48,995|0,000|0,000|0,000|
|2019|GAP|48,995|46,834|46,834|46,356|48,995|48,995|-6,627|-3,352|-6,627|
|2019|WICK|48,995|51,684|51,684|51,684|51,684|48,995|-1,371|0,000|0,000|
|2019|ACTIVITY|48,995|47,914|47,914|47,914|47,914|48,995|-6,859|0,000|0,000|
|2019|RANGE|48,995|52,168|52,168|52,168|52,168|48,995|-2,181|0,000|0,000|
|2020–21|COUNT8|57,362|57,362|55,685|57,362|55,685|57,362|0,000|-0,427|-0,427|
|2020–21|LAG7|57,362|48,279|53,885|53,885|53,885|51,757|-5,831|0,000|0,000|
|2020–21|CLOSELOC|57,362|57,132|57,362|57,362|57,362|57,362|0,000|0,000|0,000|
|2020–21|BODY|57,362|57,362|57,362|57,362|57,362|57,362|0,000|0,000|0,000|
|2020–21|GAP|57,362|57,362|57,362|57,362|57,362|57,362|0,000|0,000|0,000|
|2020–21|WICK|57,362|57,362|57,362|57,362|57,362|57,362|0,000|0,000|0,000|
|2020–21|ACTIVITY|57,362|57,362|55,281|57,362|57,362|57,362|0,000|-0,396|0,000|
|2020–21|RANGE|57,362|49,370|53,278|57,362|53,278|57,362|0,000|1,540|1,540|

**Conclusion.** Sur 48 paires-fenêtres, CHRON retient au moins un état dans 25, POOL dans 36, MATCH dans 28. CHRON modifie réellement 2 048 choix par rapport à POOL (17/48) et 1 626 par rapport à MATCH (15/48). Cinq bornes positives versus POOL ne constituent pas une amélioration robuste : quatre sont exactement LAST et le cas GAP 2017 donne 53,078 % et une borne −3,374 pp vs LAST. 2015 WICK CHRON 46,920 % vs LAST 44,059 % (borne +0,251 pp), mais exactement POOL et sous le donneur. 2018 GAP revient intégralement à LAST 55,632 %. 2019 COUNT8 CHRON 51,797 % vs POOL 50,239 %, bornes négatives. 2020–21 RANGE CHRON = LAST 57,362 %, contre POOL/MATCH 53,278 % (173 choix supprimés, borne +1,540 pp contre les deux) : simple veto, aucune réparation supplémentaire. LAG7 récent CHRON = POOL = MATCH 53,885 % (58 réparations,97 dégradations, borne −5,831 pp). Aucune paire-fenêtre ne présente une borne positive de CHRON face à tous LAST/donneur/POOL/MATCH. Aucun 60 % confirmé ni sélection de candidat à la suite de ce test.

294 scores (54 têtes historiques +240 routeurs) et 48 plafonds exploratoires, soit 342 résultats/diagnostics du lot, pas 342 modèles indépendants. Les données agrégées donnent états et scores, pas de prix, de poids ou de prédictions par date. TWIN gelé 56,317 % descriptif : ses vecteurs exacts ne sont pas disponibles sur ces origines. Réserve 2022–2026 fermée. Ne pas retuner les moitiés ou la garde : chercher une information nouvelle capable de changer les réparations, plutôt que simplement revenir à LAST.
