# GRAM — la boucle mélange temps et volume, mais on peut les séparer

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Premier test marché](../20261213_d1_price_turnover_loop/REPORT.md)

**65 610 paires synthétiques** : 729 mots de rendement, 90 ordres de volume à mêmes masses. L'aire est bilinéaire : remplacer le volume par un volume constant laisse une **pondération du rendement par sa position horaire**. La différence avec le volume réel est exactement l'aire obtenue en remplaçant le volume par son écart à sa moyenne.

Le terme volume varie dans **55 544 cas**, inverse le signe du terme temps dans **4 404** cas (6,71 %) et crée une aire non nulle à partir d'une aire temporelle nulle dans **3 140** cas. Exemple, avec une seule pause de prix suivie de cinq baisses : le volume concentré en fin de fenêtre fait passer la double aire temporelle de **+5** à l'aire observée **−10**, dont **−15** de résidu volume.

Conséquence opérationnelle : dans le test marché, une rotation des paires modifie à la fois le temps du rendement et la concentration du volume. Pour mesurer la valeur propre du volume, garder l'aire temporelle observée dans tous les bras et comparer un résidu volume réel à un résidu dont seul le volume a été déplacé. La fixture ne dit pas que cette différence prévoit la direction. Deux replays exacts ; aucun prix ou réserve.