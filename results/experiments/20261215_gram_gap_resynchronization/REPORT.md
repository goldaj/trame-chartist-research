# GRAM · Après un trou, une coupure par changement de symbole se recale vite

Deux parseurs lisent le même mot. Le second perd une lecture et redémarre vide. L'objectif n'est pas de deviner le symbole manquant, mais de savoir quand les deux parseurs retrouvent le **même fragment ouvert**, à la même origine, avec le même contexte utile à la suite.

| Sur 4 096 mots synthétiques | État identique après 1 lecture | Après 4 | Après 7 |
|---|---:|---:|---:|
| Compteur local de 4 | 0 % | 0 % | 0 % |
| Grille globale de 4 | 0 % | 100 % | 100 % |
| Coupure au changement de symbole, plafond 4 | 53,1 % | 94,1 % | **99,3 %** |
| Motif 010 comme remise à zéro, plafond 4 | 0 % | 32,0 % | 54,0 % |

La coupure au changement se recale le plus souvent plus tôt que la grille globale (la grille se recale dans tous les cas à la troisième lecture), mais elle n'a pas la même garantie : seuls **34/64** suffixes constants sont resynchronisés à sept lectures dans ce test. Un 010 complet après le trou force l'égalité quand il apparaît, mais il n'apparaît pas toujours. Pour une grammaire de marché, un marqueur d'horloge connu peut donc servir de filet de sécurité, et le débit prédictif ne devrait pas supposer que le parseur est resynchronisé avant de pouvoir l'attester.

Dans chaque cas, une fois les états égaux ils le restent sur la suite. Cette égalité ne répare pas les tokens historiques de la coupure. Le test utilise un seul décalage d'effacement et des mots binaires exhaustifs de 12 pas, pas la fréquence de trous ou de runs sur BTC. Aucun score de marché, ni réserve. Rejeu `node check.mjs`. [Protocole](PROTOCOL.md) · [Détails](metrics.json).