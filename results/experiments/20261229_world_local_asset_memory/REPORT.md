# Monde J+1 · Les mémoires locales ne dominent pas toujours les mémoires conjointes

[Protocole avant calcul](PROTOCOL.md) · [Contre-exemple trouvé au précontrôle](PREFLIGHT.md) · [Code](run.py) · [Agrégats](METRICS.json). Quatre actifs Bitstamp BTC/ETH/XRP/LTC USD, 16 SHA, 1 299 fixtures et 184 contrôles de préfixe, deux exécutions identiques (SHA-256 `2f8e9d849640da355d31fc251dcb30fc48e6de6cac6ffbb29ad0a7fc066727bf`). La première exécution a été arrêtée avant fit par l'assertion fausse sur les âges ; correction documentée avant score, aucun changement de bras ou de seuil.

**Résultat structurel.** Sur 365 origines 2019, 345 ont des âges locaux et joints différents, 1 731 resets d'axes locaux contre 3 008 conjoints. Sur 731 jours 2020–21, 662 âges différents, 3 388 contre 6 076 resets. Cependant l'âge local est *plus faible* pour au moins un actif à 122/365 et 189/731 origines (205 et 254 couples origine–actif). Une réinitialisation conjointe peut élargir plus tôt une mémoire qui, localement, reste étroite ; une rupture ultérieure se produit alors uniquement en local. Il ne faut donc pas assimiler davantage de réinitialisations globales à une mémoire systématiquement plus courte. Ces comptes sont communs aux quatre cibles, pas quatre échantillons indépendants.

| Actif/fenêtre | LAST | LAST-LOCAL | Rép./dég. | Borne vs LAST | LAST-JOINT | LAST-PAIR | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,866 % | 77/76 | -6,036 pp | 51,551 % | 50,853 % | 50,487 % | 54,010 % |
| BTC 2020–21 | 57,362 % | 51,997 % | 124/171 | -9,198 pp | 53,042 % | 53,045 % | 51,461 % | 51,586 % |
| ETH 2019 | 56,510 % | 55,108 % | 82/89 | -6,401 pp | 55,099 % | 54,353 % | 52,286 % | 53,833 % |
| ETH 2020–21 | 55,271 % | 49,899 % | 165/188 | -8,948 pp | 50,727 % | 50,161 % | 49,677 % | 50,990 % |
| XRP 2019 | 58,100 % | 52,722 % | 59/81 | -11,141 pp | 52,881 % | 53,454 % | 52,481 % | 52,066 % |
| XRP 2020–21 | 56,684 % | 53,525 % | 135/150 | -7,144 pp | 49,652 % | 51,495 % | 50,787 % | 51,714 % |
| LTC 2019 | 53,709 % | 54,167 % | 91/90 | -4,966 pp | 53,176 % | 48,799 % | 51,539 % | 51,261 % |
| LTC 2020–21 | 53,245 % | 49,331 % | 139/159 | -7,053 pp | 52,403 % | 52,122 % | 52,837 % | 50,376 % |

**Test primaire négatif.** BTC centres locaux vs conjoints diffèrent 186/365 et 363/731, rotation modifie 311/365 et 607/731 ; mais LAST-LOCAL 51,866/51,997 % ne gagne pas de façon robuste sur LAST ni sur les témoins. 2020–21 : −5,365 pp, 124R171D, borne −9,198 pp ; contre JOINT, −1,045 pp (borne −3,747 pp). XRP récent est nominalement meilleur en local qu'en joint mais toujours sous LAST. LAST-JOINT-AGE reproduit LAST sur tous les actifs/fenêtres. L'union oracle 95,748–98,091 % est non prédictive. Les quatre séries provenant de la même place, aucune indépendance de source établie. Ne pas promouvoir la mémoire locale comme mécanisme directionnel ; conserver le contre-exemple et séparer âges, intersections et resets. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC` avec archives pré-2022 épinglées.
