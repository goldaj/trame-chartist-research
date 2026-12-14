# D1 · Concaténer quatre fenêtres change parfois le signe du flux

Sur **63 dates** ayant au moins une des 211 fenêtres conservées, **37** seulement ont les quatre créneaux échantillonnés (12/9/16 par année). Le terme de comparaison *entre* créneaux dépasse en amplitude la somme des aires *dans* les créneaux sur **32/37** dates. Il change le signe sur **13/37** dates même en laissant varier l’ordre à timestamp égal, et sur **12/36** dates ayant deux signes certains sous 1 000 ms de délais indépendants simulés.

La décomposition est exacte : l’aire concaténée égale la somme intra-créneaux plus le produit orienté des totaux de créneaux. Ce produit mesure l’ordre entre **quatre prélèvements**, pas ce qui s’est réellement passé dans les longues parties non échantillonnées de la journée. Les créneaux complets couvrent 48 minutes au total. On ne rend pas les 26 dates partielles complètes par interpolation, et on ne substitue pas le signe concaténé à un flux quotidien entier. Aucun label, score ou fit ; les minima du panneau restent ceux préenregistrés.

`OPENBLAS_NUM_THREADS=1 python run.py DOSSIER_PANNEAU` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).