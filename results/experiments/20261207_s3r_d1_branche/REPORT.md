# D1-295 BRANCHE — forêt causale et décodeur par analogie

[Protocole](../../../research/s3r_d1/PROTOCOL_295_BRANCHE.md) · [Code](../../../research/token_grammar/branche_d1.py) · [Mesures](metrics.json)

| Découpage en sous-arbres | Ridge | Plus proches voisins |
|---|---:|---:|
| Fixe | 50,096 % | 49,682 % |
| Adaptatif | 50,376 % | 49,987 % |

TWIN **54,521 %**, témoin de tri **49,598 %**. Sur 1 826 origines (dont 1706 ajustables), la forêt adaptative lue par analogie change 798 décisions ; écart face à TWIN −4,534 points (IC95 de −7,616 à −1,337). Sa différence avec la forêt fixe sous le même décodeur est +0,305 point (IC95 −2,957 à +3,523) ; aucune preuve d'apport du découpage choisi, ni de l'analogie. Le Brier de la variante est aussi moins bon. Ce modèle est un histogramme de motifs d'arbres, pas un réseau qui apprend leurs fusions.

Le premier cas artificiel censé distinguer les règles avait des formes égales et a échoué avant lecture des données. Remplacé par huit signes positifs, il distingue les deux formes sans changer règles, évaluations ou paramètres. Deux relectures identiques, contrôles trou/futur et conservation des feuilles. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.branche_d1 --out out/d1-295`.
