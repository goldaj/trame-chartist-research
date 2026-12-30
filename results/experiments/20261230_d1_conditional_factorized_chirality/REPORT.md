# Factorisation conditionnelle de l'évidence ordinale · J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json) · [Parent chiralité](../20261230_d1_ordinal_triplet_chirality/REPORT.md).

**Conclusion négative pour la généralisation.** La factorisation a bien rétabli le support là où le joint était moins dense, mais ne résout pas la sélection causale des corrections. 60/60 BA parent reproduites, 48 nouveaux scores, soit 108 évaluations/rejeux. 5/48 bornes positives LAST, 3/48 COUNT8, 2/48 simultanément, toutes deux pour le témoin LAG7 sur 2017 et 2019. Aucun score >=60 %, aucune promotion. SINGLE reproduit exactement PARITY et ADD2-REV reproduit ADD2 en 6/6 fenêtres, donc le renversement est une permutation, pas une confirmation indépendante.

| Période | n | LAST | COUNT8 | PARITY | JOINT | SINGLE | ADD2 | ADD3 | ADD4 | HALF2 | ADD2-ROT | ADD2-REV | ADD2-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 47,785 | 45,689 | 47,785 | 45,340 | 49,678 | 49,079 | 43,411 | 47,083 | 45,340 | 46,272 |
| 2016 | 366 | 46,932 | 54,954 | 44,112 | 49,771 | 44,112 | 44,753 | 46,978 | 47,134 | 45,504 | 50,522 | 44,753 | 46,236 |
| 2017 | 365 | 53,403 | 49,180 | 50,607 | 49,469 | 50,607 | 52,695 | 48,149 | 43,634 | 52,695 | 53,248 | 52,695 | 59,732 |
| 2018 | 365 | 55,632 | 51,347 | 48,317 | 46,719 | 48,317 | 50,356 | 51,068 | 49,144 | 51,204 | 54,288 | 50,356 | 50,683 |
| 2019 | 365 | 48,995 | 50,239 | 47,399 | 46,950 | 47,399 | 48,347 | 48,514 | 48,164 | 48,131 | 46,851 | 48,347 | 55,524 |
| 2020–21 | 731 | 57,362 | 52,992 | 54,208 | 55,496 | 54,208 | 55,833 | 52,579 | 53,755 | 56,396 | 53,170 | 55,833 | 49,395 |

## Où se situe le plafond

- Toutes les familles marginales ont effectivement le support requis dans chacune des 48 évaluations (intersections = n). En 2020–21, ADD2 a 731/731 supports, alors que le joint discret n'avait que 647/731 en support commun TRAIN/CAL (les critères de support ne sont pas strictement identiques). ADD2 réalise 55,833 % contre JOINT 55,496 % et LAST 57,362 %, borne différentielle −1,175 point face à JOINT, −4,743 face à LAST. Les 245 décisions différentes de LAST (117R/128D) ne présentent pas une meilleure fiabilité.
- HALF2 atteint 56,396 % récent, amélioration face à COUNT8 (borne +0,501 point), mais −3,584 face à LAST, −1,322 face à JOINT. Les réparations sont déséquilibrées : classe 0 36R/60D, classe 1 63R/42D. Réduire l'évidence ajoute 44 modifications par rapport à ADD2 (26R de classe 1 et 18D de classe 0) ; aucune preuve de gain robuste.
- Ajouter MONO et COUPLE à ADD2 dégrade la BA récente (52,579 et 53,755 %). L'hypothèse conditionnelle ne rend pas les facteurs indépendants. Le NLL équilibré de SINGLE 0,689295 est meilleur que HALF2 0,690578 malgré la BA plus faible ; cela ne prouve pas une calibration supérieure ni un signal de correction.
- Le témoin retardé ADD2-LAG atteint 59,732 % en 2017 (bornes +2,195 et +3,942 face à LAST et COUNT8) puis 55,524 % en 2019 (bornes +0,451 et +0,531). En 2020–21 il chute à 49,395 %, borne −12,157 face à LAST. Le signal retardé ne se transporte donc pas ; ne pas le sélectionner a posteriori.
- Les deux gains de 2015 ADD3/ADD4 par rapport à LAST restent nettement sous COUNT8. Le contrôle ROT 2016 est aussi sous COUNT8. Ne pas confondre cinq gains relatifs ponctuels avec un progrès confirmatoire.

## Contrôles

78 125 fixtures ordinales, 116 préfixes recalculés, 6/6 SINGLE et REV exacts. Comparaison des odds factorisées par produits rationnels BigInt, y compris au seuil 1 ; NLL calculée sur la distribution équilibrée. Deux exécutions V8 mono-thread identiques, 9,414 et 9,536 s, FNV-1a 64 sur JSON compact `b639f6b286090c25`. Les 60 BA parents sont identiques. CSV épinglé pré-2022 FNV 8bc16902c74ab2e0, aucune nouvelle archive. 

```sh
node run.js /chemin/vers/csv-BTC-tronque-lignes-1-3654.csv
```

Données d'origine : [CSV épinglé](https://github.com/goldaj/trame-chartist-research/blob/17f987a290a2470940c07cc83e5f6fa05072f56a/research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv), seulement les lignes autorisées ; ne pas charger au-delà. Aucune sortie brute, poids ou prix publié. Les résultats restent DEV, pas de conclusion financière. CUT/TWIN par origine indisponibles, pas de comparaison non appariée. Ne pas retuner les poids de factorisation sur ces fenêtres ; réserve 2022–26 fermée.
