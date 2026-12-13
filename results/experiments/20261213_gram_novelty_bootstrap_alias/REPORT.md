# GRAM · La première nouveauté est automatique, la suite ne l’est pas

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`. Sur les 65 536 mots binaires de 16 lettres, la règle à dictionnaire vide ferme d’abord deux lettres et planifie automatiquement quatre. Un témoin qui fait **seulement** ce premier allongement reproduit toutes les frontières dans **64/65 536** cas. Un mot long résultant d’une nouveauté plus tardive se ferme réellement dans **65 280/65 536** cas. Les frontières du préfixe concordent après extension pour les six origines testées.

| Politique | Fragment ouvert à 16 | Nombre moyen de mots fermés |
|---|---:|---:|
| Dictionnaire vide | 26,07 % | 5,087 |
| Première paire considérée déjà connue à sa clôture | 22,92 % | 5,858 |
| Premier allongement imposé, les suivants interdits | 0 % | 7,000 |

Le témoin « premier seulement » réfute l’alias purement inaugural sur cette fixture, mais n’isole pas la valeur de l’ordre : il ne conserve ni les durées ni la fréquence de censure. Pour un témoin plus fort, apprendre uniquement sur TRAIN un automate de longueurs qui observe stade et âge mais pas le mot, puis vérifier la concordance des distributions avant de scorer. Ne pas utiliser le nombre de clôtures futures de la fenêtre pour apparier après coup. Fixture équipondérée inspirée de NOVELWORD, pas rejeu de ses résultats ni mesure de marché. Réserve fermée.