# ICE Brent COT : test de l'horloge de publication, fêtes 2021

La [circulaire ICE Futures Europe 21/221 du 17 décembre 2021](https://www.ice.com/publicdocs/circulars/21221.pdf) fixe deux exceptions pour les rapports de positionnement Brent, gasoil et certains softs. C'est une source contemporaine sur l'heure **annoncée**, pas une preuve d'heure de première réception ou un calendrier CFTC.

| Observation mardi | Publication annoncée | Heure UTC | Anticipation erronée d'une jointure au mercredi 00:00 UTC |
|---|---|---:|---:|
| 21 décembre 2021 | lundi 27 décembre 2021 | 12:00 | 132 h |
| 28 décembre 2021 | lundi 3 janvier 2022 | 12:00 | 132 h |

En hiver, Londres est à UTC+0. La seconde ligne ne peut donc pas servir à un ajustement ou à une mesure 2021 sous ce calendrier. Ne pas envoyer de requête de données 2022 pour cette qualification ; la réserve TRAME reste fermée. Même calendrier annoncé ≠ même périmètre : contrôler si le fichier correspond au Brent ICE, au futures-only ou au futures/options combiné, et l'identité de la série. Ne pas substituer WTI, un CFD, le COT or COMEX ou un rapport réglementaire voisin.

La [note ICE d'avril 2025](https://www.ice.com/publicdocs/futures/CoT_Notes.pdf) décrit un vendredi 18:30 Londres usuel avec exceptions ; la [page de transparence MiFID](https://www.ice.com/futures-europe/mifidii) mentionne un calendrier du mercredi pour son rapport de positions. Ces descriptions ne qualifient pas rétrospectivement la même série. D'abord récupérer les rapports historiques effectivement destinés à ce produit et vérifier les heures sur avis contemporains. Si disponible, tester leur ratio Managed Money net sur open interest, séparément de la variation, avec référence TWIN sur dates appariées. Pas de valeur de position ni de score BTC dans cet audit.
