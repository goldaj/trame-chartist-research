# Alignement des expansions plage/volume J1 — l'ordre ne transporte pas

Protocole gelé `a9b19e3e7357c8cb7fe8491b70edf6f34a9230d1`. FNV vérifiée, 65 536 couples binaires de huit bits, deux états du dernier signe, 116 préfixes, deux replays identiques 7 482 / 7 281 ms. 12/12 BA LAST/COUNT8 parent reprises exactement (écart 0), 60 nouvelles, 72 évaluations. Pas de nouvelle série, aucune réserve. Le support réalisé de ALIGN, rotation et inversion est de 46/54 codes dans les fixtures (OLDER prend aussi des mots de même longueur, mais la dépendance temporelle des paires réelles diffère). Le nombre de codes COUNT8 affiché dans les fixtures n'est pas le support du véritable mot de prix, car le dernier signe y est testé indépendamment ; le fit nominal ne dépend pas de ce décompte. D0 invariant à inversion simultanée et Dlead/Dlag échangés. Produits de quantification exacts dans les limites entières contrôlées.

| Fenêtre | LAST | COUNT8 | RCOUNT | VCOUNT | COUNTS | M0 | LEAD | LAG | ALIGN | ALIGN-ROT | ALIGN-REVERSE | ALIGN-OLDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 50.508 | 51.373 | 50.242 | 49.808 | 45.103 | 46.968 | 48.395 | 47.650 | 52.001 | 49.461 |
| 2016 | 46.932 | 54.954 | 51.749 | 47.527 | 52.170 | 45.119 | 48.526 | 46.136 | 44.029 | 48.764 | 49.359 | 50.211 |
| 2017 | 53.403 | 49.180 | 51.868 | 49.995 | 46.231 | 52.267 | 51.667 | 48.116 | 54.278 | 55.552 | 51.605 | 48.840 |
| 2018 | 55.632 | 51.347 | 52.685 | 46.376 | 49.144 | 46.924 | 50.192 | 51.747 | 51.889 | 51.526 | 47.647 | 50.604 |
| 2019 | 48.995 | 50.239 | 48.811 | 50.207 | 52.799 | 47.548 | 51.704 | 48.646 | 48.529 | 47.931 | 49.877 | 55.127 |
| 2020–21 | 57.362 | 52.992 | 54.022 | 54.910 | 53.599 | 48.490 | 47.351 | 55.149 | 47.507 | 47.847 | 48.432 | 53.581 |

## Dernière fenêtre, 731 jours

| Bras | R/D vs LAST | Borne vs LAST pp | vs COUNT | vs COUNTS | vs M0 | vs ROT | vs REVERSE | vs OLDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 0/0 | 0.000 | 1.056 | -0.138 | 5.160 | 4.084 | 4.799 | 0.229 |
| COUNT8 | 99/133 | -7.871 | 0.000 | -4.477 | 1.075 | 0.276 | 0.682 | -5.004 |
| RCOUNT | 133/159 | -7.566 | -2.817 | -1.434 | 1.930 | 1.880 | 1.233 | -3.769 |
| VCOUNT | 71/87 | -5.093 | -1.145 | -2.301 | 3.178 | 2.206 | 2.278 | -2.934 |
| COUNTS | 147/175 | -7.947 | -3.226 | 0.000 | 1.570 | 1.344 | 0.656 | -4.430 |
| M0 | 173/212 | -12.422 | -7.706 | -8.464 | 0.000 | -2.379 | -3.928 | -8.808 |
| LEAD | 184/251 | -15.827 | -10.030 | -10.058 | -5.025 | -3.491 | -5.552 | -10.896 |
| LAG | 129/139 | -6.092 | -2.303 | -1.834 | 3.139 | 2.874 | 2.382 | -2.853 |
| ALIGN | 128/192 | -13.127 | -8.939 | -9.536 | -3.951 | -5.002 | -5.505 | -10.398 |
| ALIGN-ROT | 212/277 | -14.825 | -9.458 | -9.837 | -3.717 | 0.000 | -5.095 | -10.103 |
| ALIGN-REVERSE | 153/211 | -12.951 | -8.127 | -9.628 | -3.648 | -3.512 | 0.000 | -8.982 |
| ALIGN-OLDER | 130/156 | -7.462 | -3.719 | -4.110 | 1.826 | 1.505 | 1.597 | 0.000 |

## Verdict

2019, témoin ALIGN-OLDER 55,127 % contre LAST 48,995 % (113R91D, borne +0,880 pp vs LAST, +0,966 pp vs COUNT) mais borne −2,833 pp face à COUNTS, −0,713 pp face au témoin inversé. Il s'agit d'un témoin de volume vieilli, pas une preuve d'alignement contemporain. Ce témoin retombe à 53,581 % en 2020/21 (130R156D, borne −7,462 pp vs LAST). En 2017 ALIGN-ROT 55,552 % vs vrai ALIGN54,278 % et LAST53,403 %, mais borne −1,814 vsLAST. En 2018 vrai ALIGN51,889 a borne +0,648 pp face à M0 mais −8,281 face à LAST. Le vrai ALIGN en 2020/21 ne fait que47,507 %, 128 réparations et 192 dommages, borne −13,127 contre 57,362 LAST ; LAG seul 55,149 % et VCOUNT54,910 restent au-dessous de LAST. 37 codes ALIGN vus dans TRAIN récent ; aucun nouveau code sur les 731 origines, mais grande différence de codes vs rotation (721), inversion (645), volume vieilli (691). L'échec ne se réduit donc pas ici à des cellules inédites, et un grand nombre de différences de token ne garantit pas de nouvelles bonnes directions.

Aucun gain robuste commun aux témoins et aucune généralisation. Ne pas retuner les deux séquences ou les lags sur ces dates. Chercher une information distincte ou un mécanisme d'identification causale des réparations disponibles. TWIN gelé non apparié, aucune inférence de rentabilité, réserve fermée.

Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>`, agrégats seulement.

**Précision de convention (29 décembre, contrôle ultérieur).** OLDER utilise exactement les expansions de volume i−14..i−7, donc un indice d'expansion commun au mot courant i−7..i. Ce n'est pas le bloc disjoint i−15..i−8 employé en H1. [Contrôle de frontière et croisements de têtes](../20261229_d1_older_alignment_disjoint/REPORT.md) : les 72 BA originales sont reproduites sans changement, mais le gain local 2019 ne survit pas à la convention disjointe. Ne pas interpréter le résultat comme validation du retard intégral ni retuner ce retard.
