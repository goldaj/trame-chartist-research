# BTC : le meilleur candidat de ce menu ne bat pas le repère

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur les jeux historiques figés, **aucun des huit candidats par horizon ne dépasse le repère**. À H+1 sur 43 800 heures, CUT reste à **55,714 %** ; le meilleur candidat alternatif, `whole`, est à **55,543 %** (−0,172 point). À J+1 sur 1 826 jours, TWIN reste à **54,521 %** ; le meilleur, `compass`, est à **53,521 %** (−1,000 point). Ce sont des comparaisons des mêmes probabilités historiques avec le même seuil `p > prior`, non de nouveaux modèles.

| Horizon | Meilleur autre candidat | p individuelle unilatérale, blocs 7 j | p contrôlant le menu, blocs 7 j | p contrôlant le menu, blocs 14 j |
|---|---|---:|---:|---:|
| H+1 | `whole` | 0,9910 | 1,0000 | 1,0000 |
| J+1 | `compass` | 0,8682 | 0,9979 | 0,9990 |

On a tiré 10 000 séries de signes communs aux candidats dans chaque horizon pour conserver leurs corrélations. Pour illustrer la pénalité de sélection, à 7 jours, la marge simultanée de ces deux candidats est respectivement 0,170 et 2,102 points, dépendante de leur variabilité. Elle s’ajoute à une comparaison positive observée pour décider si sa borne basse franchit zéro. Ce n’est ni une estimation de la limite de prédictibilité ni un correctif rétrospectif des centaines d’autres grammaires. Le verdict n’a pas changé avec des blocs de 14 jours.

Réserve 2022–2026 fermée. Rejouer `OPENBLAS_NUM_THREADS=1 python3 run.py DOSSIER_RACINE` avec les deux références épinglées.