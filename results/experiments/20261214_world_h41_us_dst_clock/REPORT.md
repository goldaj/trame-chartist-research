# WORLD : le fuseau américain déplace H.4.1 même lorsque l’heure locale ne change pas

Le [calendrier Fed de mars 2021](https://www.federalreserve.gov/newsevents/2021-march.htm) indique **16 h 30 ET** pour les quatre jeudis. Contrôle avant/après le passage à l’heure d’été aux États-Unis :

| Édition originale | Heure programmée UTC via America/New_York | Première origine H+1 UTC entière après l’heure |
|---|---|---|
| [11 mars 2021](https://www.federalreserve.gov/releases/h41/20210311/) | 21 h 30 | 22 h 00 |
| [18 mars 2021](https://www.federalreserve.gov/releases/h41/20210318/default.htm) | 20 h 30 | 21 h 00 |
| [25 mars 2021](https://www.federalreserve.gov/releases/h41/20210325/) | 20 h 30 | 21 h 00 |

L’heure ne doit pas être convertie depuis le fuseau du poste, ni rester à UTC−5 toute l’année. Le décalage d’une heure peut changer un test d’événement H+1 sans toucher à la première origine J+1 UTC de ces trois exemples. N’utiliser cette table que comme **calendrier programmé** : ni le téléchargement ni l’heure de réception de fichier ne sont prouvés. Avant d’étendre aux 261 pointeurs, établir le couple édition et calendrier, résoudre les jours fériés, et conserver une sensibilité prudente au retard. Aucun fit ni réserve.
