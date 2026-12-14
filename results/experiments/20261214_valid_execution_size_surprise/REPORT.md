# VALID : la taille moyenne des exécutions n'aide pas à choisir le bon vote

Sur **25 819 heures / 954 jours** appariés du MONITOR, le sélecteur peut changer à chaque origine. Il voit les mêmes désaccords dans tous les bras ; seule la variable ajoutée change.

| Précision équilibrée | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,947 % | 55,116 % |
| Signature seule | 55,816 % | 53,994 % |
| Surprise de volume | 55,812 % | 53,783 % |
| Surprise du nombre d’exécutions | 55,818 % | 53,053 % |
| Volume et nombre séparés | 55,821 % | 53,135 % |
| **Surprise de taille moyenne** | **55,852 %** | **53,897 %** |

La taille moyenne ajoute seulement **0,036 point** au routeur de signatures à H+1, qui reste sous CUT (162 réparations, 185 dommages ; IC95 % du différentiel contre CUT **[−0,236 ; +0,052] point**). À J+1 elle recule de 0,097 point face à la signature seule. Les Brier sur désaccords de référence/avec taille sont 0,247159/0,247134 H+1 et 0,253053/0,253286 J+1. Aucun signal promu. C'est la taille moyenne des prints publics, pas la taille d'un ordre parent ni son initiateur.

Précontrôle UTC à trois fixtures passé. Sources officielles Binance : 53 ZIP authentifiés, hashes dans [metrics.json](metrics.json), 56 lignes hors grille écartées. Exclusion appariée de 460 heures et 141 jours de MONITOR, notamment les fenêtres sur sept jours incluant un trou ; aucun remplissage. Dernière clôture source au moins une heure avant l’origine ; pas de réception mesurée. Rejeu `python replay.py RACINE REGISTRE.json SEUILS.json ARCHIVES_BINANCE`, avec NumPy/scikit-learn, registre et seuils liés dans le [pilote précédent](../20261214_valid_native_dissent_rank_margin/REPORT.md). Aucun accès à la réserve ni export de prédictions unitaires.
