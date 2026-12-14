# H1 · Le désaccord volume/amplitude n’ajoute pas de prévision

Sur **8 760 heures** de 2021, TRAIN 2020 ne retient aucune correction pour le bras réel : **CUT reste à 53,807 %**. Les deux témoins font moins bien : volume inversé **53,535 %** (55 erreurs réparées, 79 ajoutées), amplitude seule **53,478 %** (87 réparées, 116 ajoutées). Le fait que le candidat batte ces bras en gardant exactement CUT ne valide pas le token. Son signal est non nul sur 6 814 heures, mais son coefficient est nul.

Même horloge, mêmes quarts d’heure, même règle de décision. Le contrôle inversé conserve les quatre volumes, mais dissocie leur association temporelle avec l’amplitude ; le second retire le volume. Une fixture à amplitude constante inverse le signal en renversant les rangs de volumes. Il s’agit du **volume total**, pas d’une mesure des flux agressifs. Une heure de marge avant l’origine ; aucune fenêtre MONITOR manquante, quatre fenêtres TRAIN non complètes gardent CUT. Aucun score confirmatoire.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 3600 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).