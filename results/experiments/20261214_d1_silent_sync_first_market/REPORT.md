# J+1 · Les quasi-silences changent le découpage sans améliorer TWIN

Les dix déplacements de deux heures par jour ne contiennent **aucun zéro exact** sur les 365 jours de 2021. Une bande fixée à 10 % de la médiane TRAIN transforme **123 sur 3 650 mouvements (3,37 %)** en quasi-silences. Sur la même grille, l'automate combiné ferme 214 jours, les mouvements seuls 189, les silences seuls 17 et le premier de ces deux témoins 200. Le combiné change le pas ou la présence de 40 fermetures contre ce dernier témoin, dont **17** exclusives au combiné et **3** au témoin.

Ces écarts touchent **20 erreurs TWIN**. Un oracle corrigeant parfaitement ces 20 erreurs plafonnerait à **61,140 %** sur ce lot, mais ce chiffre **n'est pas une précision de prévision** : il utilise la bonne réponse et ignore tout dommage. Le correcteur réel donne :

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Combiné | 54,909 % | 0,249678 | 20 / 23 |
| Mouvements seuls | 55,176 % | 0,249490 | 11 / 13 |
| Silences seuls | 54,882 % | 0,250427 | 0 / 3 |
| Premier des témoins | 55,484 % | 0,249403 | 20 / 21 |

La faible amélioration du Brier du candidat ne s'accompagne pas de gain directionnel ; l'intervalle de différence contre TWIN est **[−3,874 ; +2,065] points**. Pas de promotion. En 2020, **364** cibles TRAIN déterminent bande et pente ; vérifier UTC et TWIN strictement intact hors fermeture. Le repère global et la réserve ne changent pas, aucun prix ni prévision par jour publié. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
