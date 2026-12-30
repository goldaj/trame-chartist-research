# H+1 — Tables compactes causales sous support double

**Résultat négatif.** La capacité oracle de la partition compacte ne se transforme pas ici en performance robuste. Les deux fenêtres historiques de 2019 avaient déjà été observées; aucun résultat confirmatoire, réserve 2022–2026 fermée. [Protocole](PREREGISTRATION.md) fixé avant exécution.

## Résultats
|Fenêtre|Règle|BA %|Borne abs. %|Δ borne LAST (pts)|Δ borne COUNT8 (pts)|Répare|Dégrade|Support (profondeur: effectif)|
|---|---|---:|---:|---:|---:|---:|---:|---|
|Développement CAL demi 2|LAST|56,794|—|—|—|—|—|—|
|Développement CAL demi 2|COUNT8|56,753|—|—|—|—|—|—|
|Développement CAL demi 2|FULL|56,539|54,836|-1,215|-1,178|78|86|0:1313; 5:895|
|Développement CAL demi 2|FULL-SHIFT|55,803|54,199|-1,895|-1,859|74|98|0:1520; 5:688|
|Développement CAL demi 2|FULL-STABLE|56,806|55,077|-0,574|-0,559|32|33|0:1841; 5:367|
|Développement CAL demi 2|FULL-STABLE-SHIFT|56,185|54,521|-1,295|-1,293|39|53|0:2042; 5:166|
|Développement CAL demi 2|SHALLOW|56,794|55,166|0,000|-0,094|0|0|0:632; 3:1576|
|Développement CAL demi 2|SHALLOW-SHIFT|56,794|55,166|0,000|-0,094|0|0|0:1233; 3:975|
|Développement CAL demi 2|SHALLOW-STABLE|56,794|55,166|0,000|-0,094|0|0|0:952; 3:1256|
|Développement CAL demi 2|SHALLOW-STABLE-SHIFT|56,794|55,166|0,000|-0,094|0|0|0:1322; 3:886|
|Développement CAL demi 2|HIER|56,539|54,836|-1,215|-1,178|78|86|0:489; 3:824; 5:895|
|Développement CAL demi 2|HIER-SHIFT|55,803|54,199|-1,895|-1,859|74|98|0:1020; 3:500; 5:688|
|Développement CAL demi 2|HIER-STABLE|56,806|55,077|-0,574|-0,559|32|33|0:856; 3:985; 5:367|
|Développement CAL demi 2|HIER-STABLE-SHIFT|56,185|54,521|-1,295|-1,293|39|53|0:1266; 3:776; 5:166|
|2019AugSep|LAST|54,954|—|—|—|—|—|—|
|2019AugSep|COUNT8|55,268|—|—|—|—|—|—|
|2019AugSep|FULL|55,317|53,242|-0,928|-1,252|44|41|0:705; 5:630|
|2019AugSep|FULL-SHIFT|56,488|54,473|0,330|-0,026|65|49|0:908; 5:427|
|2019AugSep|FULL-STABLE|54,703|52,635|-0,927|-1,300|15|19|0:999; 5:336|
|2019AugSep|FULL-STABLE-SHIFT|56,404|54,395|0,536|0,204|39|22|0:1061; 5:274|
|2019AugSep|SHALLOW|54,954|52,848|0,000|-0,632|0|0|0:248; 3:1087|
|2019AugSep|SHALLOW-SHIFT|54,990|52,939|-0,379|-0,622|6|5|0:717; 3:618|
|2019AugSep|SHALLOW-STABLE|54,954|52,848|0,000|-0,632|0|0|0:538; 3:797|
|2019AugSep|SHALLOW-STABLE-SHIFT|54,954|52,848|0,000|-0,632|0|0|0:761; 3:574|
|2019AugSep|HIER|55,317|53,242|-0,928|-1,252|44|41|0:188; 3:517; 5:630|
|2019AugSep|HIER-SHIFT|56,524|54,493|0,299|0,012|71|54|0:584; 3:324; 5:427|
|2019AugSep|HIER-STABLE|54,703|52,635|-0,927|-1,300|15|19|0:467; 3:532; 5:336|
|2019AugSep|HIER-STABLE-SHIFT|56,404|54,395|0,536|0,204|39|22|0:684; 3:377; 5:274|
|2019NovDec|LAST|57,019|—|—|—|—|—|—|
|2019NovDec|COUNT8|57,022|—|—|—|—|—|—|
|2019NovDec|FULL|55,956|53,834|-2,143|-2,192|37|52|0:647; 5:688|
|2019NovDec|FULL-SHIFT|56,021|53,744|-2,340|-2,365|53|68|0:885; 5:450|
|2019NovDec|FULL-STABLE|57,558|55,356|-0,206|-0,229|23|16|0:926; 5:409|
|2019NovDec|FULL-STABLE-SHIFT|55,882|53,580|-2,078|-2,085|21|37|0:1060; 5:275|
|2019NovDec|SHALLOW|57,019|54,691|0,000|-0,157|0|0|0:224; 3:1111|
|2019NovDec|SHALLOW-SHIFT|56,859|54,534|-0,478|-0,543|3|5|0:693; 3:642|
|2019NovDec|SHALLOW-STABLE|57,019|54,691|0,000|-0,157|0|0|0:498; 3:837|
|2019NovDec|SHALLOW-STABLE-SHIFT|57,019|54,691|0,000|-0,157|0|0|0:731; 3:604|
|2019NovDec|HIER|55,956|53,834|-2,143|-2,192|37|52|0:161; 3:486; 5:688|
|2019NovDec|HIER-SHIFT|55,860|53,486|-2,512|-2,525|56|73|0:555; 3:330; 5:450|
|2019NovDec|HIER-STABLE|57,558|55,356|-0,206|-0,229|23|16|0:426; 3:500; 5:409|
|2019NovDec|HIER-STABLE-SHIFT|55,882|53,580|-2,078|-2,085|21|37|0:655; 3:405; 5:275|

## Interprétation
- La concordance TRAIN/CAL réduit le support effectif FULL de 971/1027 possibles (oracle du diagnostic antérieur) à 630/688 ; STABLE à 336/409. Le support ne garantit pas la fiabilité. HIER et FULL identiques hors témoins SHIFT car le niveau peu profond SHALLOW ne change aucune des décisions LAST sur ces trois fenêtres.
- Développement : LAST 56,794 %, FULL-STABLE 56,806 %, borne delta −0,574 pt. Sur août–septembre 2019, FULL-STABLE 54,703 % (15 réparations, 19 dégradations) ; sur novembre–décembre 57,558 % contre LAST 57,019 % (23 réparations,16 dégradations) mais borne delta −0,206 pt LAST et −0,229 pt COUNT8. Cela ne confirme pas la capacité oracle de 61,453/60,961 %.
- Les seules bornes LAST et COUNT8 simultanément strictement positives sur MONITOR sont des témoins à labels CAL décalés de sept observations (FULL-STABLE-SHIFT, HIER-SHIFT, HIER-STABLE-SHIFT en août–septembre). Aucun vrai bras n'a une borne LAST positive sur MONITOR. Aucune BA >=60 %. Ne pas sélectionner sur ces fenêtres ; tester plutôt une règle structurée qui agrège plusieurs cellules apparentées ou un signal indépendant.

## Audit
16 SHA source, TRAIN 4215, CAL 4416, développement 2208, MONITOR 2 ×1335. 166/166 BA parent identiques; 24 nouveaux scores MONITOR +12 développement = 202 scores/rejeux (incluant parent), hors diagnostics de capacité. 364 contrôles de préfixe et 2 fixtures supplémentaires. Deux calculs à un thread: 10,593 s et 10,527 s, fichiers JSON complets identiques (SHA256 `2b62091fc71aaf4cb79cdca3891cb2044a8dee5c8687eb5fa5dd7ad07c9b55b8`). [Code](run.py), [métriques agrégées](metrics.json). Les données brutes ne sont pas redistribuées. Aucun ordre ni déploiement.
