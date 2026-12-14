# Plus de capacité n’extrait pas de signal des centres croisés

| 8 759 heures 2021 | Linéaire | Fourier 32 | Fourier 128 |
|---|---:|---:|---:|
| Champs de base | 50,755 % | 51,028 % | 51,179 % |
| + centres ordonnés | 50,715 % | 50,652 % | 50,915 % |
| + centres permutés | 50,891 % | 51,476 % | 51,305 % |

**CUT : 53,813 %**. Le noyau n’inverse pas le classement utile : l’ordre réel reste derrière le témoin mélangé pour les deux capacités. Le bras ordonné 128 corrige 1 896 erreurs pour 2 128 nouvelles et dégrade le Brier du linéaire ordonné (.25120 contre .24988). Le meilleur score du tableau est un contrôle négatif, pas une variante à promouvoir.

8 757 heures d'apprentissage ; pas de sélection sur 2021. Métriques du modèle linéaire original reproduites. La graine et les composantes sont imbriquées à chaque type de champs, durée modèle hors chargement et extraction ~0,03–0,10 s sur un fil pour les bras non linéaires. [Pilote de transfert](../20261214_h1_center_cross_transfer/REPORT.md) · [Métriques](metrics.json). Réserve fermée ; aucun résultat par cas.
