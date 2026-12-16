# J+1 — Écarter les extrêmes fragiles ne reproduit pas les 60 % exploratoires

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression figée, sans filet | 60,260 % | 51,417 % |
| Filtre : retirer chaque clôture à tour de rôle | 59,635 % | 51,697 % |
| Témoin : même filtre sur phase décalée | 59,463 % | 51,417 % |

Le filtre désigne 32 et 29 jours fragiles (contre 26 et 23 pour le témoin de phase) ; les deux drapeaux diffèrent 46 et 40 fois, sans exclure aucun jour de l'évaluation. Face à pression non filtrée : −0,625 [−2,103 ; +0,574] puis +0,281 [0,000 ; +0,833] point, précisément une dégradation de moins en 2021 et aucune réparation supplémentaire. Le filtre ne sauve donc ni l'ancien dépassement exploratoire ni le transfert 2021. Le **60,260 % est le résultat initial reproduit à l'identique**, pas un nouveau candidat. Les sorties de pression et de déplacement restent inchangées ; seul leur emploi varie selon le filtre.

1 075 origines d'initialisation, toutes les fenêtres actives. Précontrôle UTC sur trois dates et fixture de suppression réussis. Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés. Parents épinglés, réserve fermée, pas de promotion.