# ADS : le rebond de mai 2020 n'était pas observable en mai dans cet indicateur

Audit documentaire, sans fit ni prix. Le [papier de Diebold, fig. 4–6 et §3.2](https://economics.sas.upenn.edu/system/files/working-papers/22-001%20PIER%20Paper%20Submission.pdf#page=10) distingue trois objets utiles à TRAME : date d'observation, millésime de calcul, dernier point filtré de ce millésime. Les points passés d'une trajectoire publiée peuvent être lissés à partir d'informations ultérieures. En revanche, à la fin de chaque trajectoire, filtre et lisseur coïncident (fig. 6). Ne pas confondre cette propriété avec une disponibilité à l'heure exacte de clôture.

| Millésime | Contrôle indépendant à conserver |
|---|---|
| 27 mars 2020 | Le dernier état du mois rompt avec le profil de fin février. |
| 30 avril 2020 | La trajectoire situe son minimum fin mars et remonte fin avril. |
| 29 mai 2020 | Le minimum est révisé vers la mi-avril ; le point terminal de fin mai reste très négatif. |
| 26 juin 2020 | La relecture place un retour vers zéro au début ou à la mi-mai ; celui-ci n'est clairement perçu que lors de la publication de l'emploi du 5 juin. |

C'est un **contrôle de temporalité, pas une nouvelle extraction de valeurs**. Le 5 juin ne date pas la réalisation du rebond, et une valeur positive signale une croissance au-dessus de la normale, pas un niveau d'activité retrouvé. On ne peut pas qualifier les heures historiques d'arrivée à partir de ces figures. Un futur essai ne devrait exposer que la diagonale (dernière observation de chaque millésime) après une borne conservatrice, puis comparer à l'âge/calendrier et à la même information avec retard. Pour une surprise de révision, comparer strictement la **même date d'observation** dans deux millésimes déjà disponibles.

**Accès.** La [page de la Fed de Philadelphie](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/ads) affiche 5,1 MB pour l'archive, mais la tentative depuis le cloud a expiré à 12 s sur un transfert annoncé à 172 300 363 octets ; l'incomplet a été retiré sans lire le classeur. Les [contrôles historiques de répertoire](../20261207_s3r_d1_adsdirectory/REPORT.md) avaient déjà montré un seul gros classeur. Ne pas relancer ce téléchargement intégral ; chercher des extraits millésimés bornés. Aucun nouveau millésime chiffré, aucune observation 2022–26 lue ni score recalculé.
