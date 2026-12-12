# H1 — Le chevauchement des enveloppes ne donne pas de gain directionnel

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Les 43 800 origines de CUT restent intactes ; 2017 pour les premiers résidus TRAIN et **35 040 heures couvertes** en MONITOR 2018–21. Empreintes CUT et H1 vérifiées avant lecture. Bootstrap apparié mensuel 95 %, 2 000 rééchantillonnages.

| Ajout | Précision équilibrée | Δ CUT (IC 95 %), pts | Réparées / ajoutées | Brier |
|---|---:|---:|---:|---:|
| CUT | 56,282 % | — | — | 0,244899 |
| Relation position × non-chevauchement | 56,170 % | −0,112 [−0,171 ; −0,054] | 71 / 110 | 0,244923 |
| Position seule dans l'enveloppe précédente | 56,227 % | −0,055 [−0,132 ; +0,021] | 117 / 136 | 0,244933 |
| Position seule dans la bougie courante | 56,164 % | −0,118 [−0,221 ; −0,015] | 110 / 152 | 0,244954 |
| Relation retardée d'un jour | 56,201 % | −0,081 [−0,177 ; +0,019] | 115 / 143 | 0,244893 |

La modulation par le chevauchement perd même face à la position précédente seule (IC de l'écart [−0,104 ; −0,009]). Elle ne se sépare ni du témoin interne, ni du témoin retardé, et diffère bien structurellement du descripteur statique sur 35 040 heures. Le test construit deux bougies ayant le même corps relatif mais une position précédente distincte ; il ne présuppose aucun ordre entre haut et bas intrabougie. **Ne pas retenir** ni rebalayer les paramètres de six heures sur les mêmes dates.

Reproduction depuis la racine des entrées gelées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Bougies BTC/USD Bitstamp, sélection avant 2022, même suite de cibles et seuil CUT ; aucun prix, cas individuel ou résultat réservé publié.