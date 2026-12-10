# VALID — circuits J+1 : rejeu UTC exact et différence de coupe réelle

Un rejeu scalaire, sur les mêmes historiques mais sans réutiliser l’algorithme de graphe vectoriel, retrouve les trois frontières de D1-936 **sur les 1 826 dates** ; aucun écart et aucune journée invalide sur ce support. Parmi les 953 clôtures disjointes, **794 ont lieu après** la version à deux boucles libres, 159 au même moment. La règle change donc beaucoup le découpage (83,3 % de retard sur ce masque), sans améliorer la direction (53,902 % contre 54,521 % pour TWIN). Le retard va de 77,8 % des fermetures en 2019 à 89,8 % en 2021 ; figures descriptives, pas un test de changement de régime.

Contrôle trois dates UTC/DST, deux sorties identiques, aucun réentraînement, réserve fermée. [Protocole avant audit](https://github.com/goldaj/trame-chartist-research/commit/b25543da97a5d9b4c78b88bfd74ff2816f829b53).
