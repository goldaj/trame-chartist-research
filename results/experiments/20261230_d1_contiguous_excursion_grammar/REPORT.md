# J+1 — excursions contiguës et ordre des extrêmes

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), révision préalable `609f84f402e7c697689876bba5dfc792f6eed1c5`. 18/18 BA parent (LAST, COUNT8 et L/BAG) exactement reproduites à 1e−12 ; 54 nouveaux scores, 72 au total. 6 561 mots synthétiques, 116 préfixes, deux replays JS identiques 6.247/6.083 s, FNV64 JSON compact `cc7b5eaa8afb208f`. Source FNV64 8bc16902c74ab2e0, 2012–21 seulement, réserve fermée.

| Période | LAST | COUNT8 | EXC | LEN | ORDER | EXC-ORDER | BAG | EXC-ROT | ORDER-REV | EXC-ORDER-REV | EXC-LAG7 | ORDER-LAG7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 44,059 % | 55,274 % | 54,045 % | 50,056 % | 46,765 % | 53,863 % | 51,201 % | 56,738 % | 50,137 % | 49,772 % | 53,829 % | 49,941 % |
| 2016 | 46,932 % | 54,954 % | 48,617 % | 48,535 % | 46,593 % | 50,009 % | 48,388 % | 48,214 % | 49,808 % | 49,817 % | 49,744 % | 46,932 % |
| 2017 | 53,403 % | 49,180 % | 52,466 % | 52,450 % | 53,266 % | 52,619 % | 52,788 % | 53,741 % | 52,835 % | 53,142 % | 56,182 % | 54,736 % |
| 2018 | 55,632 % | 51,347 % | 54,430 % | 49,432 % | 49,586 % | 53,540 % | 51,927 % | 55,289 % | 50,946 % | 54,430 % | 52,433 % | 48,300 % |
| 2019 | 48,995 % | 50,239 % | 53,032 % | 47,830 % | 56,293 % | 54,212 % | 53,462 % | 52,750 % | 53,714 % | 53,315 % | 53,994 % | 54,877 % |
| 2020–21 | 57,362 % | 52,992 % | 50,722 % | 51,803 % | 50,782 % | 50,265 % | 51,368 % | 50,676 % | 49,327 % | 50,771 % | 52,824 % | 54,628 % |

**2019 : un effet local sans confirmation.** ORDER à 56,293 % vs LAST 48,995 % et COUNT8 50,239 %. 101 réparations/73 dégradations (classe0 35R44D, classe1 66R29D), bornes +2,735 et +1,045 pp respectivement. Mais les bornes face à BAG, inversion de l'ordre et retard7 sont −2,188, −3,483 et −3,792. L'oracle libre de cette table est exactement 56,293 %, le plafond sous support double est 56,010 %, inférieur à la table réelle car une origine est exclue par CAL (le prédicteur réel ne se replie que sur absence de support TRAIN). EXC-ORDER 54,212 % est aussi positif face à LAST/COUNT8 (+0,293/+0,053 pp), mais pas face au sac des mêmes rendements ni à l'ordre inversé. Le témoin ORDER-LAG7 54,877 % est lui aussi positif sur ces deux références (+0,931/+0,927). Aucun mécanisme causal spécifique établi.

**Période 2020–21 : échec du transport.** ORDER 50,782 % vs LAST 57,362 %, 186R221D (classe0 53R142D, classe1 133R79D), b−11,382 pp LAST et−6,580 COUNT8. 727/731 origines soutenues double, aucune cellule inédite. EXC-ORDER 50,265 % : 138R190D, b−11,709 LAST ; LEN 51,803 % avec plafond fixe double 58,382 %. Le témoin retardé ORDER-LAG7 fait 54,628 %, supérieur à l'ordre direct en brut. L'asymétrie des excursions est donc insuffisante même quand la plupart des cellules sont vues.

**Diagnostic global.** 11/54 bornes positives LAST, 3/54 simultanément LAST et COUNT, toutes2019 (dont un retard). 1/54 alias LAST, 0/54 scores ≥60 %. Meilleure BA et meilleur plafond double sur le témoin EXC-ROT en2015 : 56,738 % et59,050 %, inférieur au critère et non transporté. Aucun score n'est un résultat sur une réserve indépendante ; ne pas retuner les seuils ni traiter les sommes ppm comme une trajectoire réelle intrabougie ou un rendement composé. Les champs codeDiffEXC sont des comparaisons d'identifiants numériques ; pour des alphabets distincts ils n'établissent ni équivalence ni richesse sémantique. Aucune promotion.

Les comparaisons de retard du joint sont avec EXC-LAG7 (pas de joint retardé déclaré) ; le contrôle chronologique spécifique de ORDER utilise ORDER-LAG7. Exécuter `node run.js <CSV strictement borné aux lignes 1–3654>` dans un environnement JS sans parallélisme. Aucune donnée individuelle ni paramètre ajusté publié.
