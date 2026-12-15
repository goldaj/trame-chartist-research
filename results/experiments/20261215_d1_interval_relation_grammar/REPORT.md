# D1 : le vocabulaire d’intervalles rejoint le tronc simple en 2020, sans réplication

Découpage en trois blocs de huit heures, caractère de déplacement et caractère d’élargissement pour chaque paire. Taille identique au témoin à décalages continus, mêmes jours, seuil et régression. Le témoin à inversion d'ordre des blocs reproduit les probabilités à 10⁻¹³ : c’est bien un changement de coordonnées pour un ridge, pas une deuxième expérience indépendante.

| Année | TWIN | Tronc simple | Décalages continus | Grammaire d’intervalles |
|---|---:|---:|---:|---:|
| 2019 (365 j) | 52,50 % | 52,47 % | 50,19 % | 53,02 % |
| 2020 (366 j) | 56,65 % | 60,095 % | 59,86 % | 60,095 % |
| 2021 (365 j) | 55,70 % | 52,68 % | 52,68 % | 54,08 % |

En 2020 la grammaire et le tronc ont **exactement la même précision équilibrée**, mais 20 décisions différentes. La grammaire améliore le Brier du tronc (0,242057 → 0,241101), avec **19 corrections et 7 dégradations** par rapport à TWIN (tronc : 13 et 1). Borne inférieure 95 % par mois **56,79 %** (tronc : **57,37 %**). L’écart grammaire–version continue va de +0,24 point en 2020 à +2,82 et +1,40 points en 2019 et 2021, mais les trois IC appariés traversent zéro. La grammaire reste sous TWIN en 2021 ; le point 2020 ne prouve ni une amélioration du découpage à lui seul, ni l’atteinte de l’objectif sur un lot indépendant.

**Gel** : code, configuration, seuil de référence, empreintes des cohortes, représentations et coefficients de chaque variante et année dans le [JSON](metrics.json), sans diffusion de poids ni de sorties par cas. Aucun nouveau choix de paramètres, aucune réserve 2022–26. Les 17/19/18 mots distincts désignent seulement des combinaisons effectivement vues dans les trois années, pas des grammaires différentes.

[Protocole](PROTOCOL.md), [code de replay](check.py). Rejouer depuis le même dossier des entrées gelées du D1 volume : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Tests synthétiques sur l’intervalle et contrôle de préfixe avant chaque origine.
