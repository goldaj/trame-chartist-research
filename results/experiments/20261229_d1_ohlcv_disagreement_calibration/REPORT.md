# J+1 · Trier les désaccords OHLCV : un masque dépasse 60 % idéalement, pas le prédicteur

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 48 évaluations prédictives (dont témoin inverse exactement LAST), 18 oracles de masque, 2 rejeux identiques, 117 fixtures et 116 préfixes. TRAIN figé avant CAL annuelle, puis trois blocs CAL chronologiques ; le score agrégé est la somme non pondérée des gains équilibrés des blocs, pas le BA poolé. Les seuils 6 désignent l'absence de candidat admissible. Aucun prix, poids ni sortie par origine publié.

| TEST | n | LAST | COUNT | VOTE | GATE2 | GATE3 | RETARD | GLOBAL | Oracle GATE2 | Oracle GATE3 | Oracle union |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 47,863 | 45,121 | 45,121 | 45,787 | 45,354 | 48,579 | 48,579 | 98,903 |
| 2016 | 366 | 46,932 | 54,954 | 50,375 | 50,879 | 50,879 | 47,912 | 50,403 | 75,852 | 75,852 | 84,185 |
| 2017 | 365 | 53,403 | 49,180 | 47,705 | 47,705 | 50,596 | 51,884 | 47,705 | 74,245 | 63,772 | 89,787 |
| 2018 | 365 | 55,632 | 51,347 | 53,861 | 51,828 | 54,197 | 51,479 | 50,314 | 78,122 | 60,380 | 87,899 |
| 2019 | 365 | 48,995 | 50,239 | 51,785 | 54,060 | 54,060 | 52,998 | 54,959 | 90,675 | 90,675 | 94,398 |
| 2020–2021 | 731 | 57,362 | 52,992 | 52,064 | 56,464 | 56,464 | 56,244 | 56,314 | 61,866 | 61,866 | 88,807 |

2020–21 : GATE2 et GATE3 identiques, seuils [6,5] (seules les prédictions LAST=1 sont corrigées, et seulement si les cinq experts s'opposent). 73 bascules, **30 corrections / 43 dégâts**, BA56,464 % contre57,362, borne −2,983 pp. Le témoin retardé est proche (56,244 %, 21R/34D) et ne certifie pas l'utilité de la fraîcheur. Oracle du masque 61,866 %, seulement 30 réparations (toutes non-hausses), contre 88,807 % union libre. Pour franchir 60 % avec zéro dégât, il faudrait récupérer environ 58,6 % de son gain idéal. Ce pourcentage n'est pas une probabilité de réussite. En 2015 le même principe plafonne à 48,579 %, en 2018 le masque strict 60,380 %, en 2019 BA54,060 vs48,995 avec borne −2,119 pp. La stabilité CAL ne garantit pas la stabilité TEST. Les 151 erreurs inédites du précédent lot sont une comparaison différente (TRAIN complet, pas CAL réservée). Aucun 60 % confirmé. Réserve 2022–26 fermée.

Rejeu `node run.js chemin_du_csv_autorisé`. Prochaine hypothèse : rendre le tri asymétrique par classe et utiliser un contrôle d'abstention en tant que masque de correction, sans supprimer d'origine du score. Aucun retuning du lot.
