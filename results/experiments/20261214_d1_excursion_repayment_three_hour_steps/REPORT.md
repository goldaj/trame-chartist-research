# J+1 · Les excursions de trois heures ne changent aucune prévision

L’ancre mobile se ferme **209 jours sur 365** en 2021, l’ancre figée **152** ; 57 émissions sont donc propres à l’ancre mobile et 36 dates de fermeture changent parmi les jours communs. Les trois coefficients choisis sur 2017–20 sont nuls, donc chaque bras donne exactement **55,698 %**, comme TWIN, sans aucune réparation ni erreur ajoutée. Le dernier pas sur les mêmes activations ne fait pas mieux.

Les neuf clôtures UTC existent sur 1 458/1 461 jours TRAIN et sur tout MONITOR ; une clôture manquante conserve TWIN. Les trois fixtures UTC et les trois contrôles de préfixe passent. Les seuils restent ceux du test synthétique, pas d’optimisation répétée ni d’accès à 2022–26. Les neuf échantillons de chaque journée n’attestent pas l’absence de lacune entre eux.

`OPENBLAS_NUM_THREADS=1 python run.py TWIN.npz MINUTE{2017,2018,2019,2020,2021}.csv.gz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Horloge](utc_fixtures.json).
