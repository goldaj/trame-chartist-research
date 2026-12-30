# J+1 · Étendue et volume relatifs : différence de classes, pas de signal robuste

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `91ed20e00689f3c609ec60c71ba2d3d1440047ee` avant calcul. 414/414 BA parent à 10⁻¹², 36 nouveaux scores, 450 scores/rejeux. Deux exécutions identiques (20.494 et 20.581 s), 60106 fixtures parent, 11340 grilles d'enveloppe parent, 19737 nouvelles fixtures et 116 préfixes. Les intervalles sont historiques exploratoires, pas tests confirmatoires.

| MONITOR | LAST | COUNT8 | Étendue | Volume | Différence | Paire | Différence retard | Paire retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 53,430 | 44,059 | 45,091 | 50,406 | 51,103 | 52,550 |
| 2016 | 46,932 | 54,954 | 47,106 | 52,399 | 49,771 | 47,738 | 49,423 | 50,449 |
| 2017 | 53,403 | 49,180 | 50,730 | 51,685 | 48,253 | 47,059 | 50,437 | 51,174 |
| 2018 | 55,632 | 51,347 | 53,676 | 51,436 | 48,407 | 54,393 | 52,817 | 54,510 |
| 2019 | 48,995 | 50,239 | 53,665 | 50,676 | 50,221 | 47,566 | 48,778 | 46,633 |
| 2020–21 | 57,362 | 52,992 | 52,271 | 49,502 | 55,437 | 52,410 | 50,581 | 54,417 |

### Dernière fenêtre (731 origines)

| Bras | BA (%) | Borne absolue (%) | Borne vs LAST (pp) | R/D classe 0 | R/D classe 1 |
|---|---:|---:|---:|---:|---:|
| RV-RANGE | 52,271 | 50,081 | -7,771 | 0/141 | 128/0 |
| RV-VOL | 49,502 | 46,922 | -11,859 | 41/131 | 123/78 |
| RV-DIFF | 55,437 | 52,816 | -4,219 | 17/34 | 45/40 |
| RV-JOINT | 52,410 | 49,833 | -8,572 | 34/113 | 115/60 |
| RV-DIFF-LAG7 | 50,581 | 47,816 | -10,882 | 58/104 | 84/83 |
| RV-JOINT-LAG7 | 54,417 | 51,733 | -6,442 | 75/67 | 70/103 |

La différence relative RV-DIFF atteint 55,437 %, meilleure que les deux composantes isolées (borne +0,443 pp vs étendue et +2,673 pp vs volume), et que son témoin retardé (+1,122 pp). Mais 62 réparations contre 74 dommages, borne −4,219 pp contre LAST et −0,249 pp contre COUNT. Son résultat en 2019 est 50,221 %, borne −2,702 pp vs LAST ; l'effet marginal récent ne se transporte pas. Pour les deux bras croisés le retard modifie 456/731 codes : la baisse ne peut être écartée comme seul alias de représentation. La paire ordonnée récente est moins bonne que son retard, 52,410 vs 54,417 %. En 2015 le volume seul est strictement un alias de LAST (et plusieurs parents) ; aucun alias des six bras sur le dernier lot. Les champs `vsLag` des bras marginaux et des bras retardés sont seulement des comparaisons supplémentaires ; les vrais témoins appariés sont RV-DIFF vs RV-DIFF-LAG7 et RV-JOINT vs RV-JOINT-LAG7.

4/36 bornes positives LAST, 0/36 LAST et COUNT, 0/36 BA nominales ≥60 %, 0/36 bornes absolues ≥60 %. Aucun candidat promu, aucun retuning. Pas de prix ni poids ni prévisions par cas, pas de réserve ni ordre. Reproduction : `node run.js <CSV épinglé tronqué à 3654 lignes>`.
