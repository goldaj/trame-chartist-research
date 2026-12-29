# Coût de magnitude à H+1 : transfert négatif

29 décembre 2026. [Protocole](PROTOCOL.md) gelé au commit 0237ea77403be0742e790a0a59d6cb6396a39529 avant calcul. 16 fichiers natifs vérifiés par SHA-256, 376 contrôles de préfixe, 4 323 origines TRAIN, 4 416 inutilisées. Deux fenêtres DEV de 1 443 cas ; 20 évaluations (4 témoins, 16 pondérées), deux exécutions identiques octet pour octet ; SHA-256 du résultat `c73b4486bd0ce664727e8f0a7e02795258738eb040f9b67edce0454041b41131`. Pas de réserve 2022–2026 ni données nouvelles.

BA en %, écarts/bornes en points, R/D = réparations/dommages appariés. Les classes et les flips exacts sont dans [metrics.json](metrics.json).

## 2019AugSep (748/695 classes 0/1)

| Bras | BA | Δ LAST | Borne LAST | R/D LAST | Δ COUNT | Borne COUNT | R/D COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55,099 | 0,000 | 0,000 | 0/0 | -0,283 | -0,630 | 1/5 |
| COUNT8 | 55,381 | 0,283 | 0,000 | 5/1 | 0,000 | 0,000 | 0/0 |
| LAST-MEAN | 55,099 | 0,000 | 0,000 | 0/0 | -0,283 | -0,630 | 1/5 |
| COUNT-MEAN | 53,775 | -1,323 | -2,671 | 72/95 | -1,606 | -2,899 | 67/94 |
| LAST-CLIP | 55,099 | 0,000 | 0,000 | 0/0 | -0,283 | -0,630 | 1/5 |
| COUNT-CLIP | 54,790 | -0,309 | -1,235 | 35/40 | -0,591 | -1,460 | 30/39 |
| LAST-RANKMAG | 55,099 | 0,000 | 0,000 | 0/0 | -0,283 | -0,630 | 1/5 |
| COUNT-RANKMAG | 55,416 | 0,318 | -0,379 | 25/22 | 0,035 | -0,588 | 20/21 |
| LAST-EVENTMED | 55,099 | 0,000 | 0,000 | 0/0 | -0,283 | -0,630 | 1/5 |
| COUNT-EVENTMED | 55,134 | 0,035 | -0,588 | 20/21 | -0,248 | -0,933 | 21/26 |

## 2019NovDec (730/713 classes 0/1)

| Bras | BA | Δ LAST | Borne LAST | R/D LAST | Δ COUNT | Borne COUNT | R/D COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56,902 | 0,000 | 0,000 | 0/0 | 0,139 | -0,071 | 3/1 |
| COUNT8 | 56,764 | -0,139 | -0,349 | 1/3 | 0,000 | 0,000 | 0/0 |
| LAST-MEAN | 56,902 | 0,000 | 0,000 | 0/0 | 0,139 | -0,071 | 3/1 |
| COUNT-MEAN | 55,233 | -1,670 | -2,753 | 52/77 | -1,531 | -2,687 | 51/74 |
| LAST-CLIP | 56,902 | 0,000 | 0,000 | 0/0 | 0,139 | -0,071 | 3/1 |
| COUNT-CLIP | 56,690 | -0,212 | -0,833 | 22/25 | -0,073 | -0,657 | 21/22 |
| LAST-RANKMAG | 56,902 | 0,000 | 0,000 | 0/0 | 0,139 | -0,071 | 3/1 |
| COUNT-RANKMAG | 56,849 | -0,054 | -0,491 | 11/12 | 0,085 | -0,297 | 10/9 |
| LAST-EVENTMED | 56,902 | 0,000 | 0,000 | 0/0 | 0,139 | -0,071 | 3/1 |
| COUNT-EVENTMED | 56,987 | 0,085 | -0,297 | 10/9 | 0,223 | -0,242 | 13/10 |

## Conclusion

Les quatre variantes LAST pondérées reproduisent exactement LAST sur les deux fenêtres (zéro décision changée). Contrairement au D1, la moyenne de magnitude n'inverse donc pas l'orientation à cette échelle sur ces cohortes. COUNT-MEAN détruit 167 puis 129 décisions par rapport à LAST (72R/95D puis 52R/77D) et reste sous COUNT8. COUNT-RANKMAG gagne descriptivement contre COUNT8 dans les deux fenêtres (+0,035/+0,085 pp) mais bornes −0,588/−0,297 pp ; COUNT-EVENTMED 56,987 % sur la deuxième fenêtre (+0,085 pp contre LAST), borne −0,297 pp. Aucun bras pondéré ne présente de borne strictement positive contre les deux témoins sur les deux fenêtres. Pas de nouvelle règle promue : la pondération du prochain mouvement change le critère du fit, sans établir d'information directionnelle supplémentaire. Comparaison exploratoire non corrigée et périodes non indépendantes de la recherche antérieure. CUT 55,308 % historique uniquement à titre descriptif ; les vecteurs exacts ne sont pas appariés ici. 60 % non confirmé, réserve fermée.

## Reproduction

Python/NumPy, un thread CPU. Les quatre répertoires natifs sont passés dans cet ordre : `trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. Commande `timeout 60 python run.py <les quatre chemins>` deux fois puis comparaison des sorties. Les agrégats seuls sont publiés ; aucune prédiction par origine, prix, poids ni rendement.
