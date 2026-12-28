# J+1 — deux grammaires choisies par le token précédent

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/d1870013db7de4807d736241b374935e55150445/results/experiments/20261228_d1_median_chord_conditional_switch/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

66 évaluations, 18 026 mots synthétiques, 723 478 contrôles préfixe/réflexion/échelle ; 12 636 mots distinguent les frontières ROUTE/INVERSE, 110 distinguent le choix de mode de ROUTE/ALT. 652 durées appariées exactement. Le choix de l'horloge est verrouillé pendant le token : AREA si ses deux signes prédécesseurs médiane/aire étaient égaux, sinon MED. Aucun choix selon réponse future. Comparaison avec les deux horloges permanentes, alternance, choix inverse et témoins à durées décalées, **contenu et budget du décodeur identiques** pour tous les bras complets.

| DEV | LAST | MODE | LENGTH | ROUTE | INVERSE | ALT | ALWAYS-MED | ALWAYS-AREA | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 44,059 % | 44,690 % | 51,835 % | 49,292 % | 48,529 % | 49,343 % | 47,979 % | 50,012 % | 51,968 % | 51,884 % |
| 2016 | 53,068 % | 49,396 % | 49,661 % | 49,918 % | 49,386 % | 50,971 % | 53,727 % | 48,599 % | 49,460 % | 48,938 % | 46,795 % |
| 2017 | 46,597 % | 46,597 % | 50,637 % | 51,130 % | 54,692 % | 51,669 % | 54,233 % | 51,312 % | 48,537 % | 51,252 % | 52,083 % |
| 2018 | 44,368 % | 58,694 % | 51,599 % | 50,251 % | 53,139 % | 50,356 % | 52,042 % | 52,981 % | 53,080 % | 49,734 % | 48,432 % |
| 2019 | 51,005 % | 45,554 % | 51,387 % | 51,220 % | 51,952 % | 50,708 % | 52,618 % | 54,810 % | 48,945 % | 54,147 % | 52,036 % |
| 2020–21 | 57,362 % | 52,024 % | 52,336 % | 50,988 % | 52,315 % | 48,362 % | 54,778 % | 52,922 % | 50,660 % | 52,618 % | 51,763 % |

**2020–21** : 141 fermetures ROUTE dont 99 strictes ; INVERSE 139/101, ALT143/106, MED121/68, AREA157/132. Sur 731 jours le mode AREA est choisi 278 fois (incluant jours à l'intérieur d'un token). ROUTE a 642 codes différents d'INVERSE, 441 d'ALT, 610 de MED, 567 d'AREA, 557 de CLOCK-LAG. ROUTE 50,988 % contre LAST 57,362 %, −40 bonnes réponses nettes, borne -10,364 %. ALWAYS-MED meilleur enrichissement (54,778 %), encore sous LAST. Aucune attribution au choix dynamique.

**2018** : l'ablation MODE obtient 58,694 % vs LAST 44,368 %, +52 bonnes réponses nettes, borne +8,412 points. Mais cette référence LAST est inversée cette année à cause de cette amorce, MODE ne bat pas tous les témoins avec borne positive et donne 45,554 % en 2019 puis 52,024 % en 2020–21. C'est précisément le genre de gain local qui ne doit pas conduire à sélectionner la règle après score. ROUTE lui-même est en retrait de plusieurs témoins.

Ne pas retuner. Ce test ne réfute pas toutes les compositions conditionnelles ; il sépare la différenciation des frontières de la qualité réelle de décision. CSV Bitstamp 2012–2021, tous les jours communs, `node run.js <CSV limité aux 3654 lignes>`. Aucune réserve ni publication de prix, signal individuel ou poids.
