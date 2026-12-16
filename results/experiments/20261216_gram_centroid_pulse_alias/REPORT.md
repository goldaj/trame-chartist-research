# GRAM · Deux centres égaux peuvent cacher un décalage opposé des deux impulsions

Sur 784 paires de séquences synthétiques, **72** ont le même centre temporel. Seules **28** sont synchrones : les **44** autres cachent une avance et un retard qui se compensent. Par exemple, activité aux heures 0 et 3, volume aux heures 1 et 2 : même centre, mais le volume suit la première impulsion et précède la seconde.

| Signature restituée après clôture | Alphabet observé | Identifie la présence d’avance et retard mêlés | Reconstitue l’ordre exact des deux signes |
|---|---:|---:|---:|
| Écart des centres seul | 25 | 236 / 784 | 100 / 784 |
| Ajouter la somme des distances absolues | 40 | **784 / 784** | 128 / 784 |
| Compter simplement avances et retards | 6 | **784 / 784** | 420 / 784 |
| Deux signes ordonnés | 9 | **784 / 784** | **784 / 784** |

L’écart signé et la distance absolue détectent toute opposition dans cette fixture : dès qu’il y a un signe positif et un négatif, la somme des valeurs absolues dépasse la valeur absolue de la somme. Ils ne disent pas lequel vient d’abord. Si seul le mélange importe, deux compteurs ont un alphabet plus court ; si l’ordre importe, garder les deux signes. Cela fournit une autre lecture de la saturation de [l’encodeur J+1 à centres](../20261216_d1_volume_centroid/REPORT.md), sans montrer que les vraies journées ont le même taux de collisions. Il faudra définir des impulsions stables et comparer à masse égale, sans confondre appariement monotone et causalité économique. Rien n’est émis avant la clôture du bloc. Aucun score de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
