# J+1 · Mémoire des erreurs réalisées de LAST

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement eb623a849caad854150ffb47267619c7da7a337f. 312/312 BA parent identiques, 54 nouveaux bras-fenêtres, 366 évaluations/rejeux. Le vecteur d'état est calculé exclusivement à partir des erreurs de LAST ajusté TRAIN sur les origines antérieures à l'origine courante ; la cible précédente est connue au moment du prochain token. Au début de CAL, les premières mémoires contiennent des réalisations déjà connues de TRAIN (en échantillon) ; aucune estimation MONITOR n'est utilisée pour ajuster les six cellules. Pas de mise à jour des paramètres après CAL. 

| MONITOR | LAST | COUNT | ERR3 | retard | shift | ERR7 | retard | shift | ERR21 | retard | shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 48.684 | 49.122 | 44.508 | 49.333 | 47.911 | 44.941 | 56.224 | 44.059 | 44.059 |
| 2016 | 46.932 | 54.954 | 52.564 | 54.570 | 49.038 | 53.068 | 53.068 | 52.427 | 52.189 | 53.791 | 47.582 |
| 2017 | 53.403 | 49.180 | 46.550 | 45.339 | 47.299 | 46.304 | 48.795 | 52.268 | 45.245 | 46.704 | 53.403 |
| 2018 | 55.632 | 51.347 | 45.597 | 49.381 | 47.108 | 45.417 | 46.945 | 48.992 | 45.185 | 44.637 | 50.870 |
| 2019 | 48.995 | 50.239 | 51.656 | 49.760 | 45.936 | 46.056 | 50.322 | 50.126 | 48.014 | 49.144 | 48.995 |
| 2020–21 | 57.362 | 52.992 | 55.425 | 52.102 | 42.399 | 49.872 | 48.748 | 44.324 | 51.437 | 51.162 | 45.368 |

**2020–21.** ERR3 55,425 %, contre LAST 57,362 %, borne appariée −4,497 points. 51 réparations, 67 dommages sur 118 décisions modifiées (classe 0 : 24R/21D ; classe 1 : 27R/46D). Les six cellules disposent d'au moins cinq exemples par classe en CAL, les 731 origines sont couvertes. Le code diffère du témoin retardé sur 326/731 dates ; borne +0,746 vs retard et +8,098 vs label décalé, mais aucune preuve de gain contre le modèle à battre. ERR7 49,872 % (192R/236D, borne −11,808), ERR21 51,437 % (162R/175D, borne −8,969 ; toutes les bascules de 0 vers 1, 663/731 origines supportées). Le délai modifie l'état, pas nécessairement la direction de bascule.

**2015.** ERR21 atteint 56,224 %, borne +3,165 vs LAST très faible à 44,059 %, mais −5,025 vs COUNT et 48,014 % en 2019. Aucun transport. 4/54 bornes positives LAST, 0/54 positives LAST et COUNT, 0/54 nominales ≥60 %. Aucun résultat promu.

**Contrôles** : 136 fixtures distinctes exhaustives (tous mots binaires de 3 et 7 erreurs, complément, exclusion du résultat courant), 756 contrôles de préfixes des neuf états avec mutation du label courant et suppression des futurs, 116 préfixes des caractéristiques parent ; deux replays identiques 11.197 et 11.146 s. FNV des données épinglées 8bc16902c74ab2e0. Réserve fermée. Les états de mémoire sont supportés mais l'information apportée ne transfère pas ; il ne suffit pas de construire une partition à faible cardinalité. Tester une autre information ou une structure temporelle différente préspécifiée, plutôt que réajuster les trois fenêtres sur MONITOR.
