# GLD et BTC aux mêmes dates · Les deux scores restent exploratoires

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 995 origines TRAIN 2015–18 et 756 MONITOR 2019–21 pour **chacun**. Dix origines TRAIN GLD disparaissent par rapport au pilote puisque l’historique BTC épinglé commence en 2015. Clôture quotidienne négociée GLD contre BTC Bitstamp 16 h NY, de séance GLD à séance GLD : pas d’ajout de week-end ou de faux jours, et **pas la cible TWIN**.

| Courbe cible | Rendements seuls | + Franchissement strict | + Premier retour |
|---|---:|---:|---:|
| GLD | 47,057 % | 46,501 % | 46,015 % |
| BTC sur horloge GLD | 51,648 % | 51,834 % | 52,371 % |

Le strict BTC ajoute 0,186 point (4 réparations, 3 dommages ; borne à 95 % −0,307 point). Le premier retour BTC fait +0,723 point mais la borne est −1,567. Les 252/285 émissions strictes sur ces deux courbes ne démontrent donc pas de gain directionnel transférable. Ces résultats ne comparent pas causalement la difficulté intrinsèque des actifs : le calendrier est commun mais la microstructure ne l’est pas, et le découpage de BTC n’est pas sa journée UTC. Pas de nouveau seuil ni de sélection sur ce lot réemployé.

Rejeu : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py ARCHIVE_GLD DOSSIER_M1_BTC`. Archives d’entrée vérifiées, aucune valeur réservée utilisée, aucun cours ou cas unitaire publié.
