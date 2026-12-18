# Token-monde : garder séparées les trois horloges GDELT

**GAL exclu pour le protocole 2017–21 ; GKG 2.1 reste une source à qualifier, pas un signal testé.**

| Horloge | Sens et conséquence |
|---|---|
| Publication de l'article | L'horodatage précis est optionnel dans GKG. Pour GAL, le champ date peut contenir cette heure ou une heure de détection ; des articles anciens peuvent apparaître récemment. Ne l'utiliser ni comme date de disponibilité du flux, ni comme garantie qu'un traitement ou un article était visible à cette heure. |
| Traitement GDELT | L'identifiant GKG encode le lot de traitement. Le codebook appelle aussi la colonne DATE une date de publication mais l'indique commune aux lignes du lot ; l'heure précise propre à l'article est un champ séparé. Pour l'ingestion, conserver identifiant de lot, date précise facultative, langue et provenance sans les substituer. |
| Publication/réception du fichier | Le rythme nominal de GKG est 15 min depuis février 2015. Ce n'est pas une borne documentée sur la distribution exacte des fichiers, ni sur la réception de leurs octets par un client à chaque date. L'heure du nom de fichier ou un en-tête observé aujourd'hui ne constitue pas un reçu d'époque. |

Le [lancement de GAL](https://blog.gdeltproject.org/announcing-the-gdelt-article-list-rss-feed/) est daté du 6 décembre 2021. Le premier fichier téléchargeable annoncé porte une date du 1er janvier 2020, et l'annonce distingue explicitement le lot historique recalculé du flux courant, avec nettement plus de doublons dans le premier. Donc **zéro couverture d'entraînement 2017–19** sur ce canal et au plus 26 jours calendaires de MONITOR sous le régime annoncé (même en comptant tout le jour du lancement). Ne pas traiter 2020–21 rétrospectif comme un flux effectivement reçu ; différer artificiellement les dates n'ajoute pas les millésimes manquants.

Alternative à qualifier : le [flux GKG en production depuis 2015](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/), le [codebook GKG 2.1](https://data.gdeltproject.org/documentation/GDELT-Global_Knowledge_Graph_Codebook-V2.1.pdf) et le [détail des horodatages d'article depuis 2016](https://blog.gdeltproject.org/new-gkg-2-0-article-metadata-fields/). Avant assemblage avec les bougies : préenregistrer une petite grille de lots 2017–21, attester leur provenance et première disponibilité, conserver les retards et trous, puis dédupliquer en ligne sans connaissance des lots futurs. Comparer un comptage de mentions crypto par domaine à son exposition totale aux articles et à un témoin non-crypto ; masquer les dates non attestées au lieu de les convertir en zéros. Un test de sensibilité à un retard n'est pas une preuve de réception historique.

Audit de documentation primaire seulement : aucun téléchargement d'articles, entraînement, score BTC ou accès à la réserve 2022–26.
