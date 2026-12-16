# GEN-ROUTER-1: routeur génétique, première confrontation BTC J+1

**Pas de gain directionnel.** Sur les 731 mêmes clôtures (2020–21), les deux recherches choisissent exactement la même règle en TRAIN et donnent **55,437 %** de précision équilibrée contre **56,317 % pour TWIN**. Sept décisions changent : **0 correction, 7 nouvelles erreurs**. Le témoin à une condition obtient 56,041 % (0 correction, 2 nouvelles erreurs). Aucune méthode n'est promue.

| Modèle | 2020 (366) | 2021 (365) | 2020–21 (731) |
|---|---:|---:|---:|
| TWIN | 56,652 % | 55,698 % | **56,317 %** |
| Règle à une condition | 56,652 % | 55,149 % | 56,041 % |
| Génétique ou hasard | 55,704 % | 54,895 % | 55,437 % |

L'écart génétique–TWIN a un intervalle bootstrap par paquets de 14 jours (quantiles 5e et 95e) de **−1,493 à −0,368 point** à des fins descriptives ; génétique–hasard vaut exactement zéro. Même règle trouvée par 9/16 graines génétiques et 10/16 aléatoires ; médianes de contrôle égales à 55,437 %. Le gain du gagnant en TRAIN (moyenne des deltas annuels 2017–19, +0,427 point) ne se transmet pas. La règle retenue choisit le spécialiste de la forme 6 h quand TWIN prédit hausse et que ce spécialiste n'est pas plus éloigné du seuil que TWIN.

**Diagnostic de capacité, pas une prévision :** même si les réponses étaient connues et permettaient de choisir le bon spécialiste à chaque clôture, le menu ne dépasserait pas **58,275 %** sur ce contrôle (58,309 % sur le panel 2017–21). Augmenter le budget de recherche sur ces seuls spécialistes ne peut donc pas atteindre 60 % ici ; il faudrait une source apportant des corrections réellement différentes. Ce résultat ne tranche pas pour d'autres génomes, panels ou l'horizon H+1. Réserve 2022–26 fermée.

Rejouer deux fois avec Python 3 et NumPy, un fil : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-preq-Bitstamp.npz>`. Les deux sorties sont identiques octet pour octet ; [protocole gelé](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreinte de la sortie d48a0eed1c703eff81044901d5cea80d3d81bee20e33fa25090410a089924180. Les sorties agrégées et les empreintes des décisions sont publiées, pas les séries de prix, de probabilités ou de labels privées. Le témoin d'horloge vérifie l'alignement J+1, la marge d'entraînement en amont et le fait que chaque retour ne devient disponible qu'après sa clôture ; aucune performance de trading n'est estimée.
