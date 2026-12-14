# D1 · Le désaccord volume/amplitude ne sélectionne aucun correcteur

Sur les **365 jours** de 2021, le bras réel retient un coefficient nul en TRAIN 2020, et préserve exactement **TWIN à 55,698 %**. Les deux témoins perdent, **53,450 %** pour le volume renversé (5 réparations, 13 nouvelles erreurs), **53,504 %** pour l’amplitude seule (3, 11). Le signal réel est non nul sur 263 jours ; le fait de battre les témoins en gardant TWIN ne valide pas cette information.

Même horloge sur les trois bras, quatre tranches de six heures en laissant six heures de marge avant l’origine. Aucun flux agressif supposé : mesure de volume total uniquement. Précontrôle UTC sur les trois cas. Tous les jours MONITOR sont complets ; trois fenêtres TRAIN incomplètes gardent TWIN. Aucun accès aux années réservées, pas de nouveau choix de paramètres sur ce lot.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 86400 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).