# Londres : le stock de métal et les transferts nets ont des délais différents

Nouvelle source candidate pour le contexte physique or/argent, distincte du prix d'un fonds ou du fixing journalier. Les [statistiques de compensation LBMA](https://www.lbma.org.uk/publications/the-otc-guide/clearing-statistics) mesurent des transferts **nets** entre compensateurs, publiés mensuellement sous forme de moyennes par jour, pas le volume négocié ni les entrées/sorties des coffres. Pour un signal indépendant du prix, conserver le volume physique et le compte de transferts ; leur équivalent en dollars réutilise le fixing mensuel ([méthode LBMA](https://www.lbma.org.uk/market-standards/clearing/faqs)).

| Période observée | Date de l'article de compensation |
|---|---|
| déc. 2020 | [1er fév. 2021](https://www.lbma.org.uk/articles/latest-lbma-data-clearing-and-vault-data-december-2020) |
| janv. 2021 | [1er mars 2021](https://www.lbma.org.uk/articles/latest-lbma-data-clearing-and-vault-data-january-2021) |
| fév. 2021 | [1er avr. 2021](https://www.lbma.org.uk/articles/latest-lbma-data-clearing-and-vault-data-february-2021) |
| oct. 2021 | [1er déc. 2021](https://www.lbma.org.uk/articles/lbma-net-clearing-data-october-2021) |
| nov. 2021 | [4 janv. 2022](https://www.lbma.org.uk/articles/lbma-net-clearing-data-november-2021), donc exclu pour une disponibilité pré-2022 |

Ces éditions illustrent un décalage d'un mois intercalaire ; une date de page est un jalon de disponibilité, pas une heure de réception. Ne pas généraliser à tous les mois sans vérification. Pour le même février 2021, le stock d’argent a sa [publication distincte du 5 mars](https://www.lbma.org.uk/articles/london-vault-holdings-of-silver-end-february-2021), **27 jours avant** la page de compensation.

## Mars 2021 : une correction peut faire disparaître un prétendu choc

La [page datée du 9 avril](https://www.lbma.org.uk/articles/london-gold-and-silver-vault-holdings-end-march-2021) affiche encore 38 859 tonnes dans le corps de l’article mais présente une note de correction. La [publication datée du 10 mai](https://www.lbma.org.uk/articles/london-gold-and-silver-vault-holdings-end-april-2021) donne aussi la valeur corrigée de mars, 1 143 194 milliers d’onces troy. Par rapport aux 34 996 tonnes de février, cela fait **+1,60 %**, pas **+11,04 %** (conversion : 31,1034768 g par once troy ; arrondi du niveau corrigé ≈35 557 t). Le 10 mai est un jalon documentaire conservateur, **pas** la première heure certaine de diffusion de la correction. N’injecter ni la correction à la date du 9 avril, ni l’annonce du 9 avril en mars. Faute de copie contemporaine intacte, baliser le millésime d’origine comme candidat à vérifier et l’omettre si nécessaire.

Prochain test : réunir des éditions contemporaines additionnelles et établir par variable une clé `période,destinataire/flux,date connue,millésime` avec cut au plus tôt au prochain minuit UTC quand seule une date est attestée. Témoin d’âge/calendrier et erreurs appariées, pas de pseudo-échantillon de milliers d’heures à partir du même chiffre mensuel. Aucun fit ni score, aucune donnée disponible à partir de 2022 n’entre dans les tests. `node check.mjs` refait uniquement le calcul de révision.
