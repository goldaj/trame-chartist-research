# Cycle 60 · LEDGER : bilan des 135 variantes distinctes

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/73f020d5d3448cb106d6673423d4d82d207cd2a0/research/s3r_exotic/PROTOCOL_60_LEDGER.md). Les 34 archives des cycles 26–59 ont les mêmes 43 800 origines BTC/USD Bitstamp H1 (2017–21), les mêmes cibles et les mêmes seuils. Aucune archive rejetée. Sur 256 vecteurs de probabilités comparables, il reste **135 vecteurs uniques et 135 suites de décisions distinctes** après dédoublonnage. Ce comptage ne couvre pas les premiers cycles sur un protocole différent, ni les anciens essais du projet. Aucun marché relu, aucune réserve ouverte.

| Résultat au regroupement | Valeur |
|---|---:|
| Ancre ORBIT-4 + heure | 55,01 % |
| PIVOT, trois rangs | 55,54 % |
| WICK, rangs et mèches | 55,64 % |
| BOND, rangs, mèches et choc | 55,71 % |
| CUT, meilleur score de direction du panel | **55,71 %** |
| Meilleur Brier (ARC, témoin horloge fixe) | 0,24551 |

CUT devance l'ancre de **+0,70 pp** et gagne dans les cinq années. Son nom canonique est `53:post` parce que cette suite de décisions apparaît d'abord comme témoin d'EMBER, avant de devenir primaire dans CUT. BOND est très proche (55,7105 % contre 55,7143 %). Le meilleur score directionnel et le meilleur score probabiliste ne viennent pas du même token.

Une bande simultanée descriptive centrée sur les différences à l'ancre donne un rayon de **±0,70 pp** sur les mois et **±0,80 pp** sur les trimestres UTC. Aucune variante ne passe le test du panel entier aux deux granularités ; cette correction est plus sévère que les trois témoins prévus pour CUT. Le maximum des bornes hautes descriptives pour les scores absolus culmine à **56,61 %** (mois) / **56,86 %** (trimestres) sur ce panel. Ce n'est pas un plafond pour de nouvelles grammaires ni une garantie : les périodes ont orienté les idées successives, et les rééchantillonnages ne retirent pas cette réutilisation. Aucun 60 % atteint ou confirmé.

Contrôles : empreintes des 34 archives, identité exacte des lignes/seuils, dédoublonnage préservant l'ancre, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Après avoir rejoué les expériences sources dans exotic26…59 : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.ledger --out exotic60`. [Provenance, métriques et alias](metrics.json), données par cas hors Git.

**Suite :** garder CUT comme référence exploratoire et changer de famille. Tester un encodage de déséquilibre signé entre l'heure précédente et l'heure courante, en alignant les deux trajectoires sans supposer que leurs niveaux absolus sont comparables.
