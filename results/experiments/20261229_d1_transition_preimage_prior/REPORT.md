# Mesure des préimages J1 : aucune décision changée par trois nouveaux lissages

Protocole avant score `e44cf6eda192b032ab02f99233de10ac066656ba`. FNV source vérifiée (lignes 1–3654), 65 536 mots exhaustifs, 116 préfixes, deux replays identiques 4 062 et 3 889 ms. 108 scores, 36/36 BA parent reproduites (écart max flottant 2,11e−15 sur l'échelle 0–1), 72 nouvelles évaluations. Ces 72 évaluations ne sont pas 72 signaux distincts : pour chacune des 3 mesures, 4 alphabets et 6 fenêtres, **les décisions sont exactement les mêmes qu'avec le lissage nominal** (zéro bascule, zéro réparation/dommage), malgré les variations de la probabilité ajustée possibles. Support réalisable (MASK, RECENT, FIRST, ROT) 16/28/46/28 contre nominal 32/1250/1250/1250. Somme des multiplicités des préimages = 65 536 et masse de lissage = 4 pour chaque table ; les fréquences marginales sont calculées uniquement sur TRAIN.

| Fenêtre | LAST % | COUNT8 % | MASK % | RECENT % | FIRST % | ROT % | Décisions changées sur 12 variantes |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 50.367 | 49.307 | 50.308 | 51.934 | 0 |
| 2016 | 46.932 | 54.954 | 52.454 | 48.315 | 47.839 | 48.013 | 0 |
| 2017 | 53.403 | 49.180 | 50.263 | 49.852 | 51.361 | 49.623 | 0 |
| 2018 | 55.632 | 51.347 | 50.042 | 49.402 | 47.985 | 50.921 | 0 |
| 2019 | 48.995 | 50.239 | 50.500 | 48.164 | 56.571 | 48.778 | 0 |
| 2020–21 | 57.362 | 52.992 | 56.899 | 49.579 | 51.635 | 46.922 | 0 |

Les valeurs ci-dessus valent pour les quatre mesures sur chaque alphabet. Lissage LEGAL uniforme sur états atteignables, WORD mesure des préimages des mots binaires équiprobables, TRAIN-MARGINAL masse proportionnelle au compte total TRAIN (sans utiliser la classe). RECENT récent reste 49,579 % vs LAST 57,362 %, borne −11,633 pp et vs MASK −10,761 pp ; FIRST 2019 reste 56,571 % (borne +1,900 pp vs LAST) puis 51,635 % récent (−9,262 pp). Les trois mesures ne corrigent pas ce défaut de transport.

**Mécanisme vérifiable.** Pour un code x et sa masse commune p, la décision dépend du signe de (c1+p)(n0+4)−(c0+p)(n1+4) = c1(n0+4)−c0(n1+4)+p(n0−n1). Modifier seulement p ne change donc le signe que si le déplacement franchit cette marge, notamment aucun déplacement si les effectifs de classe sont égaux. Les résultats montrent l'absence de bascule sur ce lot, pas une identité mathématique universelle des quatre mesures ni des probabilités. Ne pas augmenter arbitrairement la masse à partir de ces résultats. Il faut une information causale qui change les décisions avec transport, pas un nouveau lissage de ces mêmes alphabets. Pas de confirmation de 60 %, aucun TWIN par origine, réserve intacte.

Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>`, agrégats détaillés dans metrics.json. Les résultats n'utilisent ni prix après 2021 ni poids ou prédictions publiés.
