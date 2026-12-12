# VALID — Embargo du routeur : pas de label TRAIN tardif, mais des décisions fragiles

Première origine MONITOR : **31/12/2019 23 h UTC**. Dernière cible réellement entrée dans les trois ajustements : **31/12/2019 22 h UTC**. La purge stricte ne retire aucune ligne et reproduit toutes les décisions. L’embargo dur de vingt heures retire sept désaccords TRAIN.

| Bras sur 17 520 heures | Modifiées vs ajustement originel | BA après embargo | BA originelle |
|---|---:|---:|---:|
| Marges seules | 8 | 55,307951 % | 55,307951 % |
| Frais | **13** | 55,336890 % | 55,331564 % |
| Retardé de sept jours | 4 | 55,273174 % | 55,284338 % |

Deux observations : le routeur initial n’a pas utilisé de cible à ou après sa première origine de score, mais retirer sept lignes déplace plus de décisions que ses **huit** bascules originales. Une performance agrégée presque identique peut masquer une première règle instable. Ne pas sélectionner l’embargo d’après ces scores. Cela ne teste ni la diffusion des cotations ni une autre période temporelle.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [routeur original](../20261212_h1_anchor_disagreement_router/check.py) renommé `router_input.py` et ses imports. [Protocole](PROTOCOL.md). Réserve fermée.
