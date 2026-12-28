# Retour d'orbite de mots binaires · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json). Deux exécutions identiques, six fenêtres, huit bras, 48 évaluations sans réserve. Le protocole est épinglé à `5e1b9ffc5a787ea5eb64df2d4e34610a059d9cb3`.

## Qualification structurelle

Les 16 mots se répartissent en six orbites de tailles 2, 4, 4, 2, 2, 2. Sur les 256 paires, 16 ont plusieurs relations valides simultanément (symétries internes). Les huit masques réalisables sont 1, 2, 3, 4, 6, 8, 9, 12 ; le masque 0 représente l'absence de précédent. 4 096 mots et 36 864 préfixes, invariance au complément, symétrie des relations et causalité par préfixe contrôlées. 16 560 retours non identiques sur les préfixes artificiels, donc le code n'est pas réduit au retour du mot exact. Les âges/identités sont calculés avant mise à jour du dictionnaire. Le support nominal du lissage contient des états non réalisables : ce choix est préenregistré, non optimisé ici ; qualification distincte d'un modèle à support légal.

## Résultats exploratoires (BA en %)

| TEST | Origines | Retours non identiques | LAST | WORD | ORBIT | ORBIT-AGE | WORD-AGE | REL | REL-AGE | REL-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 297 | 44,059 | 48,711 | 49,590 | 52,218 | 43,160 | 47,497 | 44,987 | 45,570 |
| 2016 | 366 | 285 | 53,068 | 53,590 | 53,571 | 51,291 | 48,965 | 54,560 | 53,892 | 50,907 |
| 2017 | 365 | 284 | 46,597 | 48,859 | 49,380 | 47,442 | 45,753 | 47,937 | 49,748 | 51,881 |
| 2018 | 365 | 306 | 44,368 | 51,843 | 53,044 | 50,530 | 49,685 | 51,705 | 47,542 | 47,552 |
| 2019 | 365 | 297 | 51,005 | 49,992 | 49,941 | 47,614 | 50,639 | 51,038 | 51,321 | 51,339 |
| 2020–21 | 731 | 599 | 57,362 | 52,177 | 51,990 | 49,692 | 56,795 | 52,582 | 52,802 | 56,489 |

Sur 2020–21, REL change 250 décisions contre LAST (109 réparations, 141 erreurs nouvelles, borne basse -8,395 pp). REL-AGE : 152/184, borne -8,897 pp. REL-LAG est meilleur que les variantes relationnelles contemporaines mais reste sous LAST (56,489 %, borne -4,017 pp). WORD-AGE 56,795 % reste sous LAST, même si les écarts sont moins grands. Les gains historiques de 2015 (ORBIT-AGE) et 2018 (ORBIT, REL) ne se transportent pas. La fréquence des retours non identiques (599/731) ne suffit pas à isoler une information prédictive. Aucun bras promu. Ne pas retoucher les seuils/masques sur ces dates. CUT/TWIN gelés non appariés, aucune comparaison directe prétendue.
