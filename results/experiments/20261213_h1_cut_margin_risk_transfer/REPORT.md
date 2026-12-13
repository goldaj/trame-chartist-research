# H+1 · Les petites marges CUT ne suffisent pas à sélectionner ses erreurs

| Bras | Couverture sur 17 520 h | Part des erreurs CUT pondérées | Si inversion forcée | Plafond sans dommage |
|---|---:|---:|---:|---:|
| Premier groupe, marge logit | 19,20 % | 20,36 % | 54,315 % | 64,407 % |
| Premier groupe, écart de probabilité | 19,18 % | 20,35 % | 54,316 % | 64,401 % |
| Premier groupe, horloge hachée | 20,00 % | 20,15 % | 53,323 % | 64,313 % |
| CUT sans inversion | — | — | 55,308 % | — |

**Le verrou appris ne propose aucune inversion** : sur TRAIN le taux d'erreur pondéré dans la plus petite marge reste à 48,47 %, contre 50 % requis. À H+1 l'inversion de diagnostic réparerait 1 595 erreurs mais introduirait **1 768** erreurs ; −0,993 point vs CUT, IC [−1,697 ; −0,282]. Concentrer un peu plus d'erreurs que le témoin (20,36 % vs 20,15 %) ne sélectionne pas une inversion utile. Un oracle, pas un modèle, pourrait atteindre 64,407 % : pour atteindre 60 % il faudrait obtenir au moins **51,57 %** de sa masse de corrections sans aucun dommage, davantage en présence de faux positifs. Le groupe de plus faible marge couvre 21,39 % des erreurs en 2020 et 19,41 % en 2021 ; le meilleur groupe en nombre d'erreurs change d'une année à l'autre.

Le témoin sans signal est implémenté par hachage multiplicatif 32 bits de l'origine, puis cinq bandes par quantiles TRAIN comme pour les deux autres bras (le “modulo 5” du protocole désigne ici les cinq groupes, pas une périodicité des heures ; validation de taille par les effectifs). Il n'est pas un test de randomisation à lui seul. Aucun réglage avec MONITOR. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py archive_cut.npz` (NumPy). Deux sorties identiques, SHA vérifié, réserve fermée et aucune prévision individuelle publiée. [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).