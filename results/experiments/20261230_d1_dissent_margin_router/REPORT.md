# J+1 · Marge des experts dissidents : nouveau classement, pas de sélection robuste

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `caa7273404003818ec7d7b86c78b58d77384d3d7`. 270/270 BA parent, 42 nouveaux, 312 évaluations/rejeux. 26 825 fixtures parent, 250 nouvelles fixtures distinctes (rejouées sur six fenêtres), 116 préfixes des caractéristiques et 588 préfixes du routeur gelé ; deux calculs identiques (9,100 s / 8,695 s). 34 signatures continues distinctes TRAIN/CAL dans chaque fenêtre, contre 25–27 signatures binaires au parent.

| Origines MONITOR | LAST | COUNT8 | MARG-MAX | MARG-MEAN | MARG-COUNT | MAX retard | MEAN retard | MAX shift | MEAN shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 55,274 % | 46,834 % | 49,624 % | 44,059 % | 49,231 % | 49,896 % | 48,502 % | 48,745 % |
| 2016 | 46,932 % | 54,954 % | 52,317 % | 51,694 % | 53,874 % | 53,709 % | 53,709 % | 51,566 % | 52,463 % |
| 2017 | 53,403 % | 49,180 % | 51,080 % | 46,597 % | 46,061 % | 53,750 % | 46,597 % | 51,080 % | 48,745 % |
| 2018 | 55,632 % | 51,347 % | 45,028 % | 45,016 % | 46,418 % | 44,230 % | 46,905 % | 53,756 % | 49,655 % |
| 2019 | 48,995 % | 50,239 % | 49,730 % | 49,561 % | 46,851 % | 49,854 % | 51,005 % | 51,370 % | 48,995 % |
| 2020–21 | 57,362 % | 52,992 % | 49,049 % | 52,082 % | 57,362 % | 52,918 % | 48,755 % | 42,938 % | 45,607 % |

**Résultat principal 2020–21.** La comparaison du maximum active 363 changements (149 réparations/214 dommages ; classe 0 75R81D, classe 1 74R133D). BA 49,049 %, borne appariée −12,660 points vs LAST. Moyenne : 299 changements (132R167D ; 50R86D / 82R81D), BA 52,082 %, borne −8,706 vs LAST. Le témoin count calé sur les mêmes signatures reproduit LAST, 57,362 %, aucune bascule. Le max et la moyenne changent respectivement 360 et 367 codes contre leur retard causal sur 731 jours ; les codes actifs n'ont donc pas échoué simplement par alias. Le max retard donne 52,918 % (120R130D) et la moyenne retard 48,755 %. Les marges réelles MAX et MEAN ont une borne positive contre leur témoin CAL décalé respectif, mais aucune ne dépasse LAST en borne. Le témoin MAX-SHIFT, à 729 bascules, retrouve 315 réparations et 414 dommages : la couverture presque totale ne constitue pas de discernement.

En CAL 2019, MARG-COUNT occupe surtout les deux cellules de majorité LAST (185 et 168 observations, total 353/365) ; les quatre cellules minorité/égalité sont sous le support fixé 20. Les résumés de confiance séparent ces mêmes origines en plusieurs groupes bien alimentés (MAX 122/64 et 118/59 ; MEAN 102/84 et 89/88). Cela montre que le résumé continu introduit des distinctions réellement actives, mais leur transfert est défavorable. Les cellules de confiance ne sont pas un échantillon de prévisions indépendantes.

2015 : MEAN gagne vs LAST faible (49,624 contre 44,059 %, borne +1,308), mais perd vs COUNT8 (borne −10,634), et retard MEAN fait 49,896 %. 2019 les deux têtes réelles restent sous 50 %. 7/42 bornes positives LAST, une seule parmi les deux vraies marges sur six fenêtres ; 0/42 positives LAST et COUNT, 0/42 ≥60 %. Aucune promotion.

**Décision :** ne pas retuner les marges sur ce lot. Le passage de votes binaires à confiance continue n'apporte ici aucun critère de choix des réparations minoritaires transportable. Rechercher une information extérieure ou une représentation non dupliquée qui conditionne l'erreur, plutôt que recalibrer autrement les mêmes experts. Réserve fermée ; pas de prix, de scores individuels ou de poids publiés.
