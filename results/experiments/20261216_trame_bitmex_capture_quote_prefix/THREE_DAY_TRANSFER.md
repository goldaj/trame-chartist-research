# BTC H+1 : premier transfert du déséquilibre de carnet

**Sur deux journées de test seulement**, CUT obtient **66,43 %** sur les mêmes 48 origines. Ajouter le déséquilibre signé du carnet XBTUSD donne **55,71 %**. Le résultat ne généralise pas : l'échantillon est trop petit et la référence locale à 66,43 % n'est pas le score global de CUT, ni une atteinte des 60 %.

| Variante | Score équilibré | Décisions changées | Corrections / erreurs ajoutées |
|---|---:|---:|---:|
| CUT | 66,43 % | 0 | 0 / 0 |
| Activité et dernière cotation | 66,79 % | 7 | 3 / 4 |
| + OFI, marge d'une minute | 55,71 % | 12 | 3 / 9 |
| + OFI, marge de cinq minutes sur l'OFI seulement | 58,21 % | 13 | 4 / 9 |

**Montage.** Trois journées complètes du 1er novembre pré-2022, [CSV de capture Tardis](https://docs.tardis.dev/downloadable-csv-files) pour BitMEX XBTUSD. 24 heures TRAIN de 2019, 24 en 2020 et 24 en 2021 pour MONITOR, sans réglage après les scores. La cible est la direction spot historique du panel CUT, pas le mouvement simultané du carnet. Heure de capture strictement antérieure à l'origine CUT (`t−3600`), marge fixe sur l'OFI, aucun passage entre heures ; tirs d'origine, cible et seuil inchangés. Activité = nombres de cotations et somme absolue des incréments de carnet, plus âge de la dernière cotation observée à la marge d'une minute. OFI normalisé par la somme absolue, jamais par un volume futur. Même ajustement ridge résiduel que les témoins TRAME, pénalité 0,1 et poids 0,25. Marge cinq minutes appliquée à l'OFI uniquement afin de garder le témoin d'activité commun.

Le signe brut du carnet est lisible sur une journée, mais dans ce transfert il dégrade les deux années face au témoin simple. Ne pas optimiser la marge sur ces journées. Étendre d'abord par lots chronologiques préspécifiés et comparer au flux signé des transactions sur le même support. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 three-days.py <racine CUT> <dossier Tardis>` avec les trois objets publics de novembre, nommés `tardis-YYYY-complete.gz`, et vérifiés par longueur et empreinte. [Agrégats](three-days-metrics.json). Aucun carnet brut, cote individuelle ou réserve publié.
